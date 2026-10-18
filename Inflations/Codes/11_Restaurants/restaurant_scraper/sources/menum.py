"""Public Menum.co published-menu connector; no login or ordering endpoints.

The live page repeats items in list/grid views. Source data-id is the identity;
TOTAL_MENUS is decoded as JSON without executing JavaScript. Configurable items
are excluded until their variant IDs and actual prices can be verified. A price
observed today is a published menu price; its last update/sale date is unknown.
"""
from __future__ import annotations

from collections import defaultdict
from decimal import Decimal, InvalidOperation
import json
import re
import unicodedata
from urllib.parse import quote, unquote, urlsplit, urlunsplit
from xml.etree import ElementTree

from bs4 import BeautifulSoup

from scraper_common.prices import parse_price
from scraper_common.text import tidy

from .base import PriceRow


SITEMAP_URL = 'https://menum.co/sitemap.xml'
_RESERVED = {
    'login', 'signup', 'register', 'logout', 'admin', 'dashboard', 'contact',
    'contact-us', 'about', 'about-us', 'pricing', 'privacy', 'terms', 'blog',
    'robots.txt', 'sitemap.xml', 'kendi-menunu-ekle', 'restoran-adi',
    'restaurant-name', 'klasik-tema', 'modern-tema', 'standart-tema',
    'aaa', 'asd', 'asdasd', 'viasinema', 'viasoftplay', 'viaentertainment',
}
_DEMO = re.compile(r'(?:^|[-_\s])(?:demo|deneme|test|ornek)(?:[-_\s\d]|$)|^(?:demo|deneme|test)(?:menu|restoran|restaurant|cafe)|^(?:menu|restoran|restaurant|cafe)(?:demo|deneme|test)\d*$', re.I)
_NONFOOD = re.compile(
    r'\b(?:nargile|tutun|sigara|bilardo|oyun|sinema|playstation|langirt|jeton|'
    r'kiralama|otopark|vale|kuver|bahsis|aksesuar)(?:(?:ler|lar)i?)?\b|'
    r'\b(?:tobacco|hookah|shisha|cinema|softplay|rental|accessory)s?\b|'
    r'\b(?:accessories|saatlik)\b|\b(?:giris|servis|hizmet|masa) (?:ucret(?:i|leri)|bedeli)\b|'
    r'\b(?:play time|lule degisimi|pasta volkani|canli muzik)\b'
)
_PLACEHOLDER = re.compile(
    r'^(?:test|demo|deneme)(?:[\s:._-]+(?:aciklama(?:si)?|urun aciklamasi|description|urun(?:u)?))?'
    r'[\s\d.!:;_-]*$|\blorem\s+ipsum\b'
)
_TAX_EXCLUSIVE = re.compile(
    r'\+\s*kdv\b|\bkdv\s*(?:haric(?:tir)?|dahil\s+degil(?:dir)?)\b|\bkdv[\s\x27’_-]*siz\b'
)
_UNSPECIFIED_PRODUCT_NAMES = {
    'sicak icecekler', 'soguk icecekler', 'icecekler', 'kahveler',
    'ana yemekler', 'yemekler', 'corbalar', 'salatalar', 'tatlilar',
    'mezeler', 'mesrubatlar',
}


def _fold(value) -> str:
    normalized = unicodedata.normalize('NFKD', tidy(value).casefold().replace('ı', 'i'))
    return ''.join(char for char in normalized if not unicodedata.combining(char))


def _is_demo(value) -> bool:
    folded = _fold(value)
    return (folded.replace(' ', '-').replace('_', '-') in _RESERVED
            or re.sub(r'[-_\s]', '', folded) in {'viasinema', 'viasoftplay', 'viaentertainment'}
            or bool(_DEMO.search(folded)))


def _is_nonfood(category: str, product_name: str) -> bool:
    # "Sigara böreği" is a food name; the tobacco keyword on its own must not
    # discard it. A tobacco category still excludes every product within it.
    name = re.sub(r'\bsigara (?:boregi|borekleri)\b', '', _fold(product_name))
    folded_category = _fold(category)
    # Category labels also contain Turkish inflections and source typos such
    # as "MİNTY KARIŞIM NARGİLELE". Do not turn its Cappuccino aroma into coffee.
    return bool(re.search(r'\bnargile\w*', folded_category)
                or _NONFOOD.search(folded_category) or _NONFOOD.search(name))


def business_exclusion_reason(restaurant: str, slug: str = '') -> str | None:
    """Reject explicit nonrestaurant businesses, never a lone flower/place name."""
    normalized_slug = _fold(unquote(slug)).strip('/')
    # This otherwise opaque brand was verified in its published menu: vehicle
    # tire shine and interior cleaning products, source IDs 323056/323057.
    if normalized_slug == 'kudelcar':
        return 'automotive_retail'
    text = _fold(restaurant + ' ' + unquote(slug).replace('-', ' ').replace('_', ' '))
    food_business = re.search(r'\b(?:cafe|kafe|restoran|restaurant|bistro|coffee|kahve|pastane|patisserie|lokanta)\b', text)
    if re.search(r'\b(?:florist|cicekci(?:lik|si)?)\b', text):
        return 'florist_retail'
    if not food_business:
        if re.search(r'\bflowers\b|\bcicek\s*(?:&|ve|\+)?\s*cikolata\b', text):
            return 'florist_retail'
        if re.search(r'\botomotiv\b|\boto\s+(?:yikama|servis|temizlik|yedek parca|aksesuar|lastik)\b', text):
            return 'automotive_retail'
        if re.search(r'\b(?:kuafor|berber)\b|\bguzellik\s+(?:salonu|merkezi)\b|\bbeauty\s+(?:salon|center)\b', text):
            return 'beauty_services'
        if re.search(r'\binsaat\b|\byapi\s+malzemeleri\b', text):
            return 'construction_retail'
        if re.search(r'\bsu\s*aritma\b|suaritma$', text):
            return 'water_treatment_retail'
    return None


def exclusion_reason(name: str, description: str, category: str, *,
                     restaurant_id: str = '', product_id: str = '') -> str | None:
    """Stable source-evidence rules, also usable to qualify saved observations.

    A price distribution alone is not proof of a demo. Only explicit placeholder
    text, tax-exclusion wording, or known nonfood names/categories are rejected.
    """
    # Verified public parent category "NARGİLE MENÜ" on 2026-10-15. This also
    # qualifies older stored rows whose leaf-only category lost that context.
    if restaurant_id == 'menum:RABAM-CAFE' and str(product_id) in {str(n) for n in range(325482, 325512)}:
        return 'nonfood'
    if _fold(name) in _UNSPECIFIED_PRODUCT_NAMES:
        return 'unspecified_product'
    plain_description = _plain(description)
    if _PLACEHOLDER.search(_fold(plain_description)):
        return 'placeholder'
    if _TAX_EXCLUSIVE.search(_fold(' '.join((tidy(name), plain_description, tidy(category))))):
        return 'tax_exclusive'
    if _is_nonfood(category, name):
        return 'nonfood'
    if (re.search(r'\borganizasyon\b', _fold(name))
            and re.search(r'\bservis ucreti\b', _fold(plain_description))):
        return 'nonfood'
    return None


# Northern Cyprus businesses also price in TRY but are outside the Turkish CPI.
# Menum pages print the business address; these place names identify KKTC.
_OUTSIDE_TURKEY = re.compile(r'\b(?:kktc|kuzey kibris|lefkosa|girne|gazimagusa|guzelyurt)\b')


def outside_turkey_reason(soup: BeautifulSoup) -> str | None:
    visible = ' '.join(text for text in soup.find_all(string=True)
                       if text.parent is not None and text.parent.name not in {'script', 'style', 'template', 'noscript'})
    return 'northern_cyprus' if _OUTSIDE_TURKEY.search(_fold(visible)) else None


def _canonical(url: str) -> str | None:
    try:
        parsed = urlsplit(url)
        if (parsed.scheme not in {'http', 'https'} or parsed.hostname not in {'menum.co', 'www.menum.co'}
                or parsed.username or parsed.password or parsed.port not in (None, 80, 443)):
            return None
    except (TypeError, ValueError):
        return None
    slug = unquote(parsed.path).strip('/')
    if not slug or '/' in slug or '\\' in slug or slug in {'.', '..'}:
        return None
    folded = _fold(slug)
    if _is_demo(folded):
        return None
    # Do not invent case-insensitivity. The runner can compare source ID sets
    # when separately published differently-cased aliases point at one menu.
    return urlunsplit(('https', 'menum.co', '/' + quote(slug, safe='-._~'), '', ''))


def _plain(value) -> str:
    return tidy(BeautifulSoup(tidy(value), 'html.parser').get_text(' ', strip=True))


def _numeric(value) -> Decimal | None:
    """Machine fields use a decimal point, never locale/grouping inference."""
    if value is None or isinstance(value, bool):
        return None
    try:
        result = Decimal(str(value))
        return result if result.is_finite() and result > 0 else None
    except (InvalidOperation, ValueError):
        return None


def _menu_data(soup: BeautifulSoup) -> dict:
    decoder = json.JSONDecoder(parse_float=Decimal)
    records = {}
    found = False
    for script in soup.find_all('script'):
        text = script.string or script.get_text()
        for match in re.finditer(r'\bTOTAL_MENUS\s*=\s*', text):
            try:
                decoded, _ = decoder.raw_decode(text, match.end())
            except ValueError as error:
                raise ValueError('Menum ürün JSON verisi okunamadı; sayfa yapısı değişmiş olabilir.') from error
            # Menum serializes an explicitly empty PHP menu as [] rather than
            # {}. A nonempty list is still an unknown schema and is rejected.
            if decoded == []:
                decoded = {}
            if not isinstance(decoded, dict):
                raise ValueError('Menum TOTAL_MENUS beklenen nesne biçiminde değil.')
            found = True
            for key, value in decoded.items():
                if key in records and records[key] != value:
                    raise ValueError('Menum sayfasında çelişkili ürün verileri var.')
                records[key] = value
    if not found:
        raise ValueError('Menum ürün verisi doğrulanamadı; boş menü kabul edilmedi.')
    return records


def _official_cards(soup: BeautifulSoup):
    """Read the observed official theme's render inputs, not sample HTML nodes."""
    for node in soup.select('.on-parent-category-click[data-catname][data-menu][data-subcats]'):
        try:
            direct = json.loads(node['data-menu'], parse_float=Decimal)
            subcategories = json.loads(node['data-subcats'], parse_float=Decimal)
        except (ValueError, TypeError) as error:
            raise ValueError('Menum kategori ürün JSON verisi okunamadı.') from error
        if not isinstance(direct, list) or not isinstance(subcategories, list):
            raise ValueError('Menum kategori ürün verisi beklenen liste biçiminde değil.')
        parent_category = tidy(node['data-catname'])
        groups = [(parent_category, direct)]
        for subcategory in subcategories:
            if not isinstance(subcategory, dict) or not isinstance(subcategory.get('cat_products'), list):
                raise ValueError('Menum alt kategori ürün verisi doğrulanamadı.')
            child_category = tidy(subcategory.get('cat_name'))
            # Keep the observed hierarchy: "NARGİLE / ADALYA" must not lose
            # its nonfood parent and look like an unrelated flavor category.
            category = (' / '.join((parent_category, child_category))
                        if parent_category and _fold(parent_category) != _fold(child_category)
                        else child_category or parent_category)
            groups.append((category, subcategory['cat_products']))
        for category, products in groups:
            for product in products:
                if not isinstance(product, dict):
                    raise ValueError('Menum kategori içinde geçersiz ürün kaydı var.')
                yield {
                    'data-id': tidy(product.get('id')), 'data-name': product.get('name'),
                    'data-description': product.get('description'), 'data-amount': product.get('price'),
                    'data-price': product.get('price2'), 'data-active': product.get('active'),
                    'data-category': category,
                }


class MenumProvider:
    name = 'menum'

    def __init__(self):
        self.last_stats = {}

    def accepts(self, url: str) -> bool:
        return _canonical(url) is not None

    def discover(self, client):
        try:
            root = ElementTree.fromstring(client.get(SITEMAP_URL))
        except ElementTree.ParseError as error:
            raise ValueError('Menum sitemap geçerli XML değil.') from error
        if root.tag.rsplit('}', 1)[-1] != 'urlset':
            raise ValueError('Menum sitemap beklenen urlset biçiminde değil.')
        seen = set()
        for entry in root:
            if entry.tag.rsplit('}', 1)[-1] != 'url':
                continue
            location = next((child.text for child in entry if child.tag.rsplit('}', 1)[-1] == 'loc'), None)
            canonical = _canonical(tidy(location)) if location else None
            if canonical and canonical not in seen:
                seen.add(canonical)
                yield canonical

    def fetch(self, url: str, client) -> list[PriceRow]:
        canonical = _canonical(url)
        if canonical is None:
            raise ValueError('Geçersiz veya örnek/test Menum menü adresi.')
        self.last_stats = {
            'url': canonical, 'cards': 0, 'source_items': 0, 'duplicates': 0,
            'excluded_nonfood': 0, 'excluded_configurable': 0,
            'excluded_placeholder': 0, 'excluded_tax_exclusive': 0,
            'excluded_unspecified_product': 0,
            'excluded_inactive': 0, 'excluded_currency': 0, 'excluded_image_only': 0,
            'excluded_business': 0, 'excluded_outside_turkey': 0,
            'invalid_or_ambiguous': 0, 'accepted': 0,
            'price_basis': 'observed_published_menu_price', 'source_last_updated': None,
            'country_verified': False, 'empty_menu': False,
        }
        soup = BeautifulSoup(client.get(canonical), 'html.parser')
        heading = soup.select_one('.qr-cover__name')
        restaurant = tidy(heading.get_text(' ', strip=True)) if heading else ''
        theme = 'qr' if heading else 'restro'
        if not restaurant:
            # The public restro theme puts a repeated tagline in a child span;
            # only the h3's own text is the actual establishment name.
            heading = soup.select_one('.header-details > h3')
            restaurant = tidy(' '.join(heading.find_all(string=True, recursive=False))) if heading else ''
        if not restaurant:
            heading = soup.select_one('h1.h3.fw-bold.mt-0')
            restaurant = tidy(heading.get_text(' ', strip=True)) if heading else ''
            theme = 'official'
        if not restaurant:
            raise ValueError('Menum işletme başlığı bulunamadı; menü doğrulanamadı.')
        self.last_stats['theme'] = theme
        slug = unquote(urlsplit(canonical).path).strip('/')
        business_reason = business_exclusion_reason(restaurant, slug)
        if business_reason:
            self.last_stats.update(excluded_business=1, business_exclusion_reason=business_reason)
            return []
        if _is_demo(restaurant):
            self.last_stats['excluded_demo'] = 1
            return []
        if outside_turkey_reason(soup):
            self.last_stats['excluded_outside_turkey'] = 1
            return []
        script_text = '\n'.join(script.string or script.get_text() for script in soup.find_all('script'))
        # Observed flipbook pages publish only menu images, with no source
        # product IDs. They cannot enter a fixed-product price panel.
        flipbook_asset = any('/restaurant-templates/flipbook/' in str(node.get('src') or node.get('href') or '')
                             for node in soup.select('script[src], link[href]'))
        if (flipbook_asset and soup.select_one('.page > img')
                and not re.search(r'\bTOTAL_MENUS\s*=', script_text)
                and not soup.select_one('.ajax-item-listing[data-id], .section-menu[data-id][data-name], .on-parent-category-click[data-menu]')):
            self.last_stats.update(theme='flipbook', excluded_image_only=1)
            return []
        currencies = set(re.findall(r'\bCURRENCY_SIGN\s*=\s*[\"\']([^\"\']+)[\"\']', script_text))
        # JSON-compatible scripts may spell the observed lira sign as \u20ba.
        # Decode only Unicode escapes; never evaluate JavaScript.
        currencies = {re.sub(r'\\u([0-9a-fA-F]{4})', lambda match: chr(int(match[1], 16)),
                             currency) for currency in currencies}
        currencies = {tidy(currency) for currency in currencies}
        known_non_try = {'$', '€', '£', 'USD', 'EUR', 'GBP', 'AZN', '₼', '₽', 'RUB',
                         'CHF', 'AED', 'SAR', '₴', 'UAH', '¥', 'JPY', 'CNY'}
        if len(currencies) == 1 and currencies.issubset(known_non_try):
            self.last_stats.update(excluded_currency=1, source_currency=next(iter(currencies)))
            return []
        if not currencies or not currencies.issubset({'₺', 'TL', 'TRY'}):
            raise ValueError('Menum para birimi TRY olarak doğrulanamadı; fiyatlar kullanılmadı.')
        metadata = _menu_data(soup)
        grouped = defaultdict(list)
        for card in soup.select('.ajax-item-listing[data-id], .section-menu[data-id][data-name]'):
            grouped[tidy(card.get('data-id'))].append(card)
        for card in _official_cards(soup):
            grouped[card['data-id']].append(card)
        self.last_stats.update(cards=sum(map(len, grouped.values())), source_items=len(grouped),
                               duplicates=sum(max(0, len(cards) - 1) for cards in grouped.values()))
        if not metadata and not grouped:
            self.last_stats['empty_menu'] = True
            return []
        if not metadata or not grouped:
            raise ValueError('Menum ürün kartları ile ürün JSON verisi uyuşmuyor; menü biçimi değişmiş olabilir.')
        legacy_categories = {
            tidy(link.get('data-catid')): tidy(link.get_text(' ', strip=True))
            for link in soup.select('.menu-category[data-catid]')
        }
        restaurant_id = 'menum:' + slug
        output = []
        for product_id, cards in grouped.items():
            item = metadata.get(product_id)
            if (not re.fullmatch(r'[1-9]\d*', product_id) or not isinstance(item, dict)
                    or str(item.get('id')) != product_id):
                self.last_stats['invalid_or_ambiguous'] += 1
                continue
            if item.get('variants') or item.get('variant_options') or item.get('extras'):
                self.last_stats['excluded_configurable'] += 1
                continue
            records = []
            excluded = None
            for card in cards:
                product_name = tidy(card.get('data-name'))
                if isinstance(card, dict):
                    category = card['data-category']
                    if tidy(card.get('data-active')) == '0':
                        excluded = 'inactive'
                        break
                    if tidy(card.get('data-active')) != '1':
                        records.append(None)
                        continue
                else:
                    section = card.find_parent(class_='qr-section')
                    title = section.select_one('.qr-section-title') if section else None
                    category = tidy(title.get_text(' ', strip=True)) if title else ''
                    if not category:
                        legacy_section = card.find_parent(class_='menu-category-item')
                        if legacy_section:
                            category_ids = [match[1] for name in legacy_section.get('class', [])
                                            if (match := re.fullmatch(r'menu-category-(\d+)', name))]
                            category = legacy_categories.get(category_ids[0], '') if len(category_ids) == 1 else ''
                description = _plain(card.get('data-description'))
                reason = exclusion_reason(product_name, description, category,
                                          restaurant_id=restaurant_id, product_id=product_id)
                if reason:
                    excluded = reason
                    break
                displayed = tidy(card.get('data-price'))
                # A source-level TRY setting does not justify reading a card
                # explicitly marked in another currency.
                if re.search(r'[$€£]|\b(?:USD|EUR|GBP|AZN)\b', displayed, re.I):
                    records.append(None)
                    continue
                price = parse_price(displayed)
                amount, json_price = _numeric(card.get('data-amount')), _numeric(item.get('price'))
                if (not product_name or product_name != tidy(item.get('title')) or price is None
                        or price != amount or price != json_price
                        or description != _plain(item.get('description'))):
                    records.append(None)
                    continue
                records.append((product_name, price, description, category))
            if excluded:
                self.last_stats['excluded_' + excluded] += 1
                continue
            if not records or any(record is None for record in records) or len({record[:3] for record in records}) != 1:
                self.last_stats['invalid_or_ambiguous'] += 1
                continue
            product_name, price, description, category = records[0]
            output.append(PriceRow(
                name=f'{restaurant} | [{restaurant_id}] | {product_name}', price=price, source_url=canonical,
                details={
                    'source': self.name, 'restaurant': restaurant, 'restaurant_id': restaurant_id,
                    'product_id': product_id, 'product_name': product_name, 'description': description,
                    'category': category, 'currency': 'TRY', 'country': '', 'country_verified': False,
                    'identity_quality': 'source_id',
                    'identity_method': 'menum_category_json_id' if theme == 'official' else 'menum_data_id',
                    'price_basis': 'observed_published_menu_price', 'source_last_updated': None,
                    'menu_slug': slug,
                },
            ))
        self.last_stats['accepted'] = len(output)
        return output
