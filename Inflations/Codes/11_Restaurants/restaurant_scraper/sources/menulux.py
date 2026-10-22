"""Public Menulux guest menus, verified against the app on 2026-10-15.

The public app's app/app.module.js calls GetCustomerSummary and GetMenu with
the current hostname as ``weburl``. No account, order or management API is used.
Only simple products are admitted: option prices differ between the card and
detail views, so configurable products are deliberately excluded. The app maps
CurrencyID 1 to TRY and renders simple products from Product.Price.
"""
from __future__ import annotations

from collections import Counter
from decimal import Decimal, InvalidOperation
import json
import re
from typing import Any
import unicodedata
from urllib.parse import urlencode, urlsplit

from bs4 import BeautifulSoup

from scraper_common.http import AccessChallengeError
from scraper_common.prices import parse_price
from scraper_common.text import tidy

from .base import PriceRow

API_ROOT = 'https://menuluxmenuapi.azurewebsites.net/api/MobileAPI/'
# Published public links, individually fetched and checked; never enumerate IDs.
CURATED_URLS = (
    'https://fi712.qr.menulux.com/',
    'https://stalk2.qr.menulux.com/',
    'https://istasyon1923.qr.menulux.com/',
    'https://zevahir360.qr.menulux.com/',
    'https://keyfrestaurant.qr.menulux.com/',  # Own website confirms Didim/Aydin.
)
SEED_URLS = CURATED_URLS
_VERIFIED_TR_HOSTS = {urlsplit(url).hostname for url in CURATED_URLS}
_HOST = re.compile(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.qr\.menulux\.com')


def canonical_url(url: str) -> str:
    """Accept only public tenant root URLs, excluding customer/table overrides."""
    try:
        parts = urlsplit(url)
        if (parts.scheme not in {'http', 'https'} or not _HOST.fullmatch(parts.hostname or '')
                or parts.username is not None or parts.password is not None or parts.port is not None
                or parts.path not in {'', '/'} or parts.query):
            raise ValueError
    except (TypeError, ValueError):
        raise ValueError('Menulux için https://işletme.qr.menulux.com/ menü bağlantısı gerekir.') from None
    return f'https://{parts.hostname}/'


def api_urls(url: str) -> tuple[str, str]:
    host = urlsplit(canonical_url(url)).hostname
    query = urlencode({'weburl': host})
    return (API_ROOT + 'GetCustomerSummary?' + query,
            API_ROOT + 'GetMenu?' + query + '&language=TR')


def _object(payload: str | dict, label: str) -> dict:
    if isinstance(payload, str):
        try:
            payload = json.loads(payload, parse_float=Decimal)
        except (ValueError, TypeError):
            visible = BeautifulSoup(payload, 'html.parser').get_text(' ', strip=True).casefold()
            if any(marker in visible for marker in ('captcha', 'verify you are human', 'just a moment',
                                                    'access denied', 'request blocked', 'robot olmadığınızı')):
                raise AccessChallengeError('Menulux doğrulama/erişim engeli gösterdi; durduruldu.') from None
            raise ValueError(f'Menulux {label} yanıtı geçerli JSON değil.') from None
    if not isinstance(payload, dict):
        raise ValueError(f'Menulux {label} yanıtı nesne olmalı.')
    return payload


def _id(value: Any) -> str:
    if value is None or isinstance(value, bool):
        return ''
    try:
        number = Decimal(str(value))
        if number.is_finite() and number > 0 and number == number.to_integral_value():
            return str(int(number))
    except (ValueError, InvalidOperation):
        pass
    return ''


def _plain(value: Any) -> str:
    return tidy(BeautifulSoup(str(value or ''), 'html.parser').get_text(' ', strip=True))


def _fold(value: str) -> str:
    # Turkish capital İ.casefold() produces i + combining dot. Remove that dot
    # along with accents before comparing labels, without changing CSV names.
    decomposed = unicodedata.normalize('NFKD', value.casefold())
    return ''.join(char for char in decomposed if not unicodedata.combining(char)).replace('ı', 'i')


_SERVICE_FEE = re.compile(
    r'\b(?:servis\s+(?:ucret(?:i|leri)?|bedel(?:i|leri)?)|kuver|couvert|cover\s+charge|service\s+(?:fee|charge))\b'
)
_NON_FOOD_CATEGORY = re.compile(
    r'\b(?:nargile\w*|tutun\w*|sigara\w*|hookah\w*|shisha\w*|tobacco|bilardo|billiards)\b'
)
_GAMES_RENTAL_CATEGORY = re.compile(
    r'^(?:oyun(?:lar|larimiz)?(?:\s+(?:ucretleri|salonu))?|games?(?:\s+fees)?|'
    r'(?:ekipman\s+)?kiralama(?:\s+(?:hizmetleri|ucretleri))?|rentals?(?:\s+fees)?)$'
)
_TAX_EXCLUSIVE = re.compile(
    r'(?:\+\s*(?:%\s*\d+(?:[.,]\d+)?\s*)?(?:kdv|vat)\b|'
    r'\bkdv\s+(?:haric(?:tir)?|dahil\s+degil(?:dir)?)\b|'
    r"\bkdv['’]?\s*siz(?:dir)?\b|"
    r'\bvat\s+(?:excluded|not\s+included)\b|\b(?:excluding|excludes)\s+vat\b|'
    r'\bplus\s+(?:vat|kdv)\b)'
)


def _tax_exclusive(name: str, description: str) -> bool:
    """Reject explicit tax-exclusive quotes without estimating any tax amount."""
    return bool(_TAX_EXCLUSIVE.search(_fold(name + ' ' + description)))


def _non_food(name: str, category: str) -> bool:
    """Exclude explicit charges and non-food categories, not normal service text.

    Two saved menus contain 'PASTA SERVİS ÜCRETİ KİŞİ BAŞI' and 'KAHVALTI
    SERVİS ÜCRETİ'. Do not reject e.g. 'Porsiyon kebap servis' or descriptions
    mentioning serving. Alcohol remains within restaurant food/drink scope.
    """
    folded_category = _fold(category)
    return bool(_SERVICE_FEE.search(_fold(name)) or _SERVICE_FEE.search(folded_category)
                or _NON_FOOD_CATEGORY.search(folded_category)
                or _GAMES_RENTAL_CATEGORY.fullmatch(folded_category))


def exclusion_reason(name: str, description: str, category: str) -> str | None:
    """Public conservative quality rule, also usable on a captured panel row."""
    name, description, category = _plain(name), _plain(description), _plain(category)
    if _non_food(name, category):
        return 'nonfood'
    if _tax_exclusive(name, description):
        return 'tax_exclusive'
    return None


def _inactive(record: dict) -> bool:
    # Status -1 is explicitly disabled/grey in the app. Unknown states are not
    # safely comparable available products; deleted records are never admitted.
    return record.get('Deleted') not in (None, False, 0) or str(record.get('Status')) != '1'


def parse_menu(menu_payload: str | dict, customer_payload: str | dict, url: str,
               *, diagnostics: dict | None = None) -> list[PriceRow]:
    """Parse a menu with stable customer/product IDs; report skipped counts.

    Currency alone cannot establish country. The four reviewed seed hosts are
    Turkish; other tenants retain an unknown country for the caller to review.
    Aliases of one CustomerID produce the same identity, not extra branches.
    """
    source_url = canonical_url(url)
    menu = _object(menu_payload, 'menü')
    customer = _object(customer_payload, 'işletme')
    customer_id = _id(customer.get('CustomerID'))
    if not customer_id or customer_id != _id(menu.get('CustomerID')):
        raise ValueError('Menulux işletme ve menü kimlikleri uyuşmuyor.')
    if _id(menu.get('CurrencyID')) != '1' or tidy(menu.get('Currency')).upper() not in {'₺', 'TRY', 'TL'}:
        raise ValueError('Menulux menüsü açıkça Türk lirası kullanmıyor; kabul edilmedi.')
    if _inactive(menu):
        raise ValueError('Menulux menüsü aktif değil.')
    settings = _object(customer.get('Settings') or {}, 'ayar')
    if str(settings.get('QrMenuOrderMode', 0)) == '4' or str(menu.get('PricingType', 0)) != '0':
        raise ValueError('Rezervasyona veya özel fiyatlamaya bağlı Menulux menüsü desteklenmiyor.')
    groups = menu.get('MenuGroup')
    if not isinstance(groups, list):
        raise ValueError('Menulux menü grupları bulunamadı.')
    restaurant = _plain(customer.get('Name') or customer.get('Title') or menu.get('Name'))
    if not restaurant:
        raise ValueError('Menulux işletme adı bulunamadı.')
    host = urlsplit(source_url).hostname
    country = 'TR' if host in _VERIFIED_TR_HOSTS else ''
    explicit_country = tidy(customer.get('CountryCode')).upper()
    if explicit_country and explicit_country not in {'TR', 'TURKEY', 'TÜRKİYE'}:
        raise ValueError('Menulux işletmesi Türkiye dışında.')
    if explicit_country:
        country = 'TR'
    counts = Counter()
    candidates: dict[str, PriceRow] = {}
    conflicting: set[str] = set()
    flat_groups: list[tuple[dict, bool]] = []

    def walk(items: list, parent_inactive: bool = False, depth: int = 0):
        if depth > 15:
            raise ValueError('Menulux kategori ağacı beklenenden derin.')
        for group in items:
            if not isinstance(group, dict):
                continue
            inactive = parent_inactive or _inactive(group)
            flat_groups.append((group, inactive))
            children = group.get('MenuGroups') or []
            if isinstance(children, list):
                walk(children, inactive, depth + 1)

    walk(groups)
    inactive_ids = {_id(g.get('MenuGroupID')) for g, inactive in flat_groups if inactive}
    # The live schema also represents child groups as flat ParentID references.
    for _ in range(len(flat_groups) + 1):
        added = {_id(g.get('MenuGroupID')) for g, _ in flat_groups
                 if _id(g.get('ParentID')) in inactive_ids and _id(g.get('ParentID'))}
        if added <= inactive_ids:
            break
        inactive_ids.update(added)
    inactive_ids.discard('')
    for group, inactive in flat_groups:
        products = group.get('Products') or []
        if not isinstance(products, list):
            continue
        for product in products:
            counts['product_occurrences'] += 1
            if not isinstance(product, dict):
                counts['invalid_record'] += 1
                continue
            product_id = _id(product.get('ProductID'))
            if inactive or _id(group.get('MenuGroupID')) in inactive_ids or _inactive(product):
                counts['inactive_or_deleted'] += 1
                continue
            if not product_id or (_id(product.get('CustomerID')) not in {'', customer_id}):
                counts['invalid_identity'] += 1
                continue
            # Category 9 is removed by the public application's getMenu mapper.
            features = product.get('ProductFeatureGroups') or []
            if not isinstance(features, list) or any(not isinstance(g, dict) or str(g.get('Category')) != '9'
                                                     for g in features):
                counts['configurable_product'] += 1
                continue
            name = _plain(product.get('Name'))
            price = parse_price(product.get('Price'))
            if not name or price is None:
                counts['missing_name_or_positive_price'] += 1
                continue
            category = _plain(group.get('Name'))
            description = _plain(product.get('Description'))
            reason = exclusion_reason(name, description, category)
            if reason:
                counts[{'nonfood': 'non_food_or_service_fee',
                        'tax_exclusive': 'tax_exclusive_price'}[reason]] += 1
                continue
            details = {
                'source': 'menulux', 'restaurant': restaurant,
                'restaurant_id': 'menulux:' + customer_id, 'product_id': product_id,
                'source_id': product_id, 'product_code': tidy(product.get('Code')),
                'product_name': name, 'description': description,
                'identity_quality': 'source_id', 'identity_method': 'public_menu_product_id',
                'source_unique_id': tidy(product.get('UniqueID')), 'variant_id': '',
                'category': category, 'currency': 'TRY', 'country': country,
                'country_basis': 'reviewed_public_seed' if country else 'unknown',
                'menu_id': _id(menu.get('MenuID')), 'branch_id': _id(menu.get('BranchID')),
                'source_modified_time': tidy(product.get('ModifiedTime')),
                'menu_modified_time': tidy(menu.get('ModifiedTime')),
                'lat_lng': tidy(customer.get('LatLng')), 'price_basis': 'simple_product_base_price',
            }
            row = PriceRow(f'{restaurant} [Menulux {customer_id}] | {name}', price, source_url, details)
            previous = candidates.get(product_id)
            if previous:
                counts['duplicate_occurrences'] += 1
                if (previous.price, previous.details['product_name'], previous.details['description']) != (price, name, description):
                    conflicting.add(product_id)
            else:
                candidates[product_id] = row
    result = [row for product_id, row in candidates.items() if product_id not in conflicting]
    counts['conflicting_product_ids'] = len(conflicting)
    counts['eligible_unique_products'] = len(result)
    if diagnostics is not None:
        diagnostics.update(dict(counts), restaurant_id='menulux:' + customer_id,
                           restaurant=restaurant, currency='TRY', country=country)
    return result


class MenuluxProvider:
    name = 'menulux'
    seed_urls = CURATED_URLS

    def __init__(self):
        self.last_stats: dict = {}

    @staticmethod
    def discover(client):
        # Discovery is a reviewed public seed list, not guessed tenant/API IDs.
        yield from CURATED_URLS

    @staticmethod
    def accepts(url: str) -> bool:
        try:
            canonical_url(url)
            return True
        except ValueError:
            return False

    def fetch(self, url: str, client) -> list[PriceRow]:
        self.last_stats = {}
        customer_url, menu_url = api_urls(url)
        customer = client.get(customer_url)
        menu = client.get(menu_url)
        return parse_menu(menu, customer, url, diagnostics=self.last_stats)
