"""The project's classification (CPI_category_11.csv) and the menu-item rules.

``CPI_category_11.csv`` is the only source of codes: every row's
``sub_category_number`` must be one of its terminal codes. Canteen codes
(class 1112) are excluded from the general restaurant classifier. Dedicated
campus-canteen providers use a separate explicit allowlist.

Restaurant items are classified by what the product is, not by the
provider: a cola at McDonald's is a cold beverage (1111153), a hamburger is
1111237. The project owner reaffirmed this product-based mapping on
20 November 2026; the full-service wording in the basket is not a claim
that a delivery-menu observation proves table service at the branch.
``RULES`` lists, per code, patterns over the *folded* product name
(lowercase, Turkish accents removed: "çorba" -> "corba"). A provider may add
``SECTION_CODES``: menu-section patterns that classify items whose name alone
does not ("Kendini Beğenmiş" under "Tavuk Yemekleri"). Within a tier exactly
one code must match; otherwise the item is left out as ambiguous. Set menus
and combos (a burger with fries and a drink) price several products together
and are left out, as are add-ons, sauces and products sold by weight for
home use (coffee beans).
"""
from __future__ import annotations

import csv
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import re

from .paths import CATEGORY_CSV
from .text import fold

RESTAURANT_CLASS = "111"
DEFERRED_CLASSES = ("1112",)          # only the general restaurant classifier
HOTEL_CODE = "1120101"
DORMITORY_CODES = {"private": "1120301", "public": "1120398"}


@lru_cache(maxsize=None)
def terminal_codes(csv_path: Path = CATEGORY_CSV) -> dict[str, str]:
    """code -> official name, for every terminal category in the CSV."""
    with open(csv_path, encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    codes = {}
    for row in rows:
        code = (row.get("sub_category_number") or "").strip()
        if row.get("category_number", "").strip() != "11":
            raise ValueError(f"{csv_path}: every row must have category_number 11")
        if code:
            if not re.fullmatch(r"\d{7}", code) or code in codes:
                raise ValueError(f"{csv_path}: invalid or duplicate code {code!r}")
            codes[code] = row["product_names"].strip()
    return codes


def restaurant_codes() -> set[str]:
    return {code for code in terminal_codes()
            if code.startswith(RESTAURANT_CLASS) and not code.startswith(DEFERRED_CLASSES)}


@dataclass(frozen=True)
class Rule:
    code: str
    name: tuple[re.Pattern, ...]
    exclude: tuple[re.Pattern, ...] = ()
    allow_bundles: bool = False


def _rule(code, name, exclude=(), allow_bundles=False) -> Rule:
    return Rule(code, tuple(re.compile(p) for p in name), tuple(re.compile(p) for p in exclude), allow_bundles)


_ALCOHOL = (r"\bbira|\bbeers?\b|\bsarap|\bwines?\b|\braki\b|vodka|votka|viski|whisk|\bgin\b|tekila|tequila|"
            r"\brom\b|\brum\b|likor|kokteyl|cocktail|mojito|aperol|martini|sangria|spritz")
# These named Algida ice-cream families do not contain "dondurma" in the
# source menu. In particular, Sandwich and Kakao are not a meal/drink here.
NAMED_ICE_CREAM = re.compile(r"\balgida\s+(?:magnum\b|max\s+classics\b)")
_ICE_CREAM = r"dondurma|ice ?cream|gelato|" + NAMED_ICE_CREAM.pattern
_DESSERT = r"baklava|kunefe|sutlac|tatli|\bpasta\b|\bkek\b|cheese ?cake|cookie|brownie|" + _ICE_CREAM
_WEIGHED = r"\b\d+ ?(?:gr|g|kg)\b"      # packaged coffee, sold by weight

# The patterns come from the earlier category adapters (Archive/Code), with
# the service-setting split removed: the README classifies by product.
RULES: tuple[Rule, ...] = (
    _rule("1111130", [r"corba", r"\bsoups?\b"]),
    _rule("1111131", [
        r"kuru fasulye", r"\bnohut\b", r"\bguvec", r"\bsote\b", r"\bkavurma\b", r"\bmanti\b", r"karniyarik",
        r"hunkar begendi", r"musakka", r"\bmakarna", r"spaget+i|spaghetti|penne|fet+uc+ine|lazanya|lasagna|risot+o",
        r"snitzel|schnitzel|sinitzel", r"\bbiftek|bonfile|antrikot|\bsteaks?\b|pirzola|kulbasti",
        r"\bkofte(?:si|ler)?\b", r"\bizgara\b", r"pilav", r"\btavuk (?:sis|kanat|but|pirzola|tabag)",
    ], [
        r"burger", r"sandvic|sandwich", r"\btost", r"pizz", r"\bpide\b", r"lahmacun", r"durum|\bwrap\b|\blavas|zurna",
        r"ekmek arasi|yarim ekmek|\bekmek$", r"cig ?kofte", r"icli kofte", r"corba", r"salata", r"\bmeze",
        r"hellim|sebze",
    ]),
    _rule("1111132", [r"keba[bp]", r"iskender", r"\bbeyti\b", r"\badana\b", r"\burfa\b", r"\bdoner\b", r"ali nazik"],
          [r"durum|\bwrap\b|\blavas|zurna", r"cig ?kofte", r"salgam", r"\bpide\b", r"lahmacun",
           r"urfa biber|\bisot\b", r"tantuni", r"salata", r"ekmek arasi|yarim ekmek"]),
    _rule("1111133", [r"\bpide\b"], [r"lahmacun", r"pide arasi", r"ramazan pide", r"pide ekmeg", r"\bekmek\b"]),
    # A simit sandwich is a sandwich; plain simit (1112113) is a deferred canteen code.
    _rule("1111135", [r"sandvic", r"sandwich", r"\bkumru\b", r"\bpanini\b", r"ekmek arasi", r"simit arasi",
                      r"\bciabatta\b"],
          [r"\btost", r"durum|\bwrap\b|\blavas|zurna", r"burger", r"\bpide\b", r"\bacma\b", r"pogaca",
           r"\bbore[gk]", _DESSERT]),
    _rule("1111144", [
        r"kunefe", r"baklava", r"sutlac", r"kazandibi", r"tavuk gogsu", r"kemalpasa", r"revani", r"tiramisu",
        r"cheese ?cake", r"\bsuf+le\b|souffle", r"profiterol", r"magnolia", r"brownie", r"waffle", r"dondurma",
        _ICE_CREAM, r"trilece", r"kadayif", r"\bkatmer", r"\btatli(?:si|lar|lari)?\b", r"\bekler\b",
        r"\blokma\b", r"tulumba", r"\bhelva", r"sekerpare", r"muhallebi", r"pud+ing", r"san sebastian",
        r"lava ?cake", r"\bcookie", r"\bmozaik", r"\bkek\b", r"pasta(?:si)? dilim|dilim pasta", r"\bdesserts?\b",
        r"\bmuffin", r"cinnamon roll|tarcinli rulo", r"\bdonut", r"kurabiye", r"cikolatali pasta|\bpasta dilimi",
    ], [r"tatli eksi|eksi tatli|tatli patates|tatli biber|tatli sos", r"\bsurup\b", r"milk ?shake|frap+e|frap+uc+ino"]),
    _rule("1111148", [r"kahvalti", r"breakfast", r"\bmenemen\b", r"\bomlet", r"\bomelet", r"sahanda"],
          [r"\btost", r"sandvic|sandwich", r"burger", r"pizz", r"\bpide\b", r"keba[bp]", r"\bdoner\b",
           r"durum|\bwrap\b", r"salata", r"makarna"], allow_bundles=True),
    _rule("1111152", [
        r"\bcay(?:i|lar|lari)?\b", r"\btea\b", r"\bkahve(?:si|leri|ler)?\b", r"coffee", r"espres+o", r"americano",
        r"\blat+e(?:si)?\b", r"cap+uc+h?ino", r"mac+hiato", r"\bmoc(?:h|c)a\b", r"flat ?white", r"cortado",
        r"ristret+o", r"\blungo\b", r"\bfiltre\b", r"sahlep|\bsalep", r"sicak cikolata|hot chocolate",
        r"\bchai\b", r"\bkakao\b",
    ], [
        r"\bice\b|\biced\b|buzlu|soguk|frap+e|frap+uc+ino|frozen|cold ?brew|\bcool\b|milk ?shake|smoothie|affogato",
        r"fuse ?tea|lipton|refresha", _DESSERT, _WEIGHED, r"\bkapsul|\bcekirdek|\bvia\b|\bkupa\b|\bmug\b|termos",
        r"\birish\b|baileys|likor|liqueur|amaretto|viski|whisk|\brom\b|\brum\b|konyak",
    ]),
    _rule("1111153", [
        r"\bkola\b|\bcola\b|coca|pepsi", r"fanta|sprite|\b7 ?up\b|gazoz|schweppes|\btonik\b|\btonic\b",
        r"\bsoda(?:si)?\b|maden suyu", r"\bsu\b|\bwater\b|\bsuyu\b|\bsulari\b|\bjuice\b|nektar|cappy",
        r"limonata|lemonade|salgam|\bboza\b", r"fuse ?tea|lipton|ice ?tea|\biced\b|buzlu|\bsoguk\b|frap+e|frap+uc+ino",
        r"frozen|cold ?brew|refresha", r"milk ?shake|smoothie|churchill|red ?bull|enerji icecegi|energy drink",
    ], [
        r"\bayran\b", _DESSERT, r"\bmeze|sandvic|sandwich|salata|corba|bore[gk]", r"\bet suyu|kemik suyu|tavuk suyu",
        _ALCOHOL, _WEIGHED,
    ]),
    _rule("1111155", [r"\bayran\b"], [r"ayran ?asi", r"corba"]),
    _rule("1111156", [
        r"\bbira(?:lar|si)?\b|\bbeers?\b", r"\befes\b|tuborg|carlsberg|bomonti|heineken|\bcorona\b",
        r"\braki(?:si)?\b", r"\bsarap(?:lar|lari|i)?\b|\bwines?\b|prosecco", r"viski|whisk(?:e)?y",
        r"\bvodka\b|\bvotka\b|\bgin\b|tekila|tequila|\brom\b|\brum\b", r"kokteyl|cocktail|mojito",
    ], [r"alkolsuz|alcohol ?free|non[- ]?alcoholic|\b0[.,]0\b|virgin|mocktail", r"\bsirke", r"\bsos(?:lu|u)?\b"]),
    _rule("1111207", [r"cig ?kofte|cigkofte"],
          [r"\bayran\b|kola|cola|salgam|gazoz|\bsu\b|soda|fanta|icecek", r"marul|limon|nar eksi",
           r"tatli|baklava|sutlac|kunefe"]),
    _rule("1111231", [r"pizz"], [r"hamur", r"pizza ekmeg"]),
    _rule("1111237", [r"burger"], [r"burger (?:koftesi|ekmegi)"]),
)

# A set menu or combo prices several products together: by its name, or by
# a menu section that holds only such offers ("Menüler", "Fırsatlar").
BUNDLE = re.compile(r"\bmenu(?:su|leri|ler)?\b|\bkombo\b|\bcombo\b|\bkampanya|\bfirsat|\bset(?:i)?\b|\+|&|\bikili\b|"
                    r"\bbox\b|\bbundle\b|happy meal|\b\d+ ?['’]?(?:li|lu)\b")
BUNDLE_SECTION = re.compile(r"\bmenu(?:ler|leri)\b|\bfirsat|\bkampanya|\bkombo|\bcombo|ozel menu|\bpaket menu")
# Merchandise and equipment sold by restaurants (bags, coffee presses, filters).
GOODS = re.compile(r"\bcanta|\bbag\b|termal|tasima|\bkupa\b|\bmug\b|termos|\bpresi?\b|\bpress\b|kagidi|"
                   r"demleme|\bekipman|oyuncak")
ADDON = re.compile(r"\bekstra\b|\bextra\b|\bilave\b|\bsos(?:u|lar)?\b|\bsauce\b|\bgarnitur|\btopping|\bketcap|"
                   r"\bmayonez|\bhardal\b|\bbaharati\b|\bposet\b")
# Raw meat and other groceries sold for cooking at home.
RAW = re.compile(r"\(cig\)|\bcig (?:urun|et|kiyma)|\bkiyma\b|\bkusbasi\b|"
                 r"\b(?:pisirilmemis|pisirmelik|uncooked|unbaked)\b")
# Do not confuse a donation/test catalogue entry with a consumer meal.
# The fused source title "testbagispizzasi" must also be recognised.
NON_CONSUMPTION = re.compile(r"\bbagis(?:\b|pizz)|\bdonation\b|\btest(?:\b|bagis|pizz)|\bdemo\b")


@dataclass(frozen=True)
class Classified:
    code: str | None
    reason: str          # matched, matched_by_section, bundle, addon, ambiguous, unmatched


def compile_sections(section_codes: dict[str, str] | None) -> tuple[tuple[re.Pattern, str], ...]:
    """Compile a provider's ``SECTION_CODES`` (folded section pattern -> code)."""
    compiled = []
    allowed = restaurant_codes()
    for pattern, code in (section_codes or {}).items():
        if code not in allowed:
            raise ValueError(f"SECTION_CODES: {code!r} is not a restaurant code in CPI_category_11.csv")
        compiled.append((re.compile(pattern), code))
    return tuple(compiled)


def compile_names(name_codes: dict[str, str] | None, extra_codes: set[str] = frozenset()
                  ) -> tuple[tuple[re.Pattern, str], ...]:
    """Compile a provider's ``NAME_CODES`` (folded full-name pattern -> code).

    These are exceptions the project owner approved for one provider, such
    as plain simit at Simit Sarayı under the canteen code; a code outside
    the restaurant codes must also be in the provider's ``EXTRA_CODES``.
    """
    compiled = []
    allowed = restaurant_codes() | (set(extra_codes) & set(terminal_codes()))
    for pattern, code in (name_codes or {}).items():
        if code not in allowed:
            raise ValueError(f"NAME_CODES: {code!r} is not allowed for this provider")
        compiled.append((re.compile(pattern), code))
    return tuple(compiled)


def compile_overrides(section_overrides: dict[str, str | None] | None) -> tuple[tuple[re.Pattern, str | None], ...]:
    """Compile a provider's ``SECTION_OVERRIDES`` (folded section pattern -> code
    or None). Unlike ``SECTION_CODES`` they win over the name rules: every item
    of such a section gets that code ("Yanar Döner" under "Orta Boy Pizzalar"
    is a pizza, not a kebab), or is left out when the code is None."""
    allowed = restaurant_codes()
    for code in (section_overrides or {}).values():
        if code is not None and code not in allowed:
            raise ValueError(f"SECTION_OVERRIDES: {code!r} is not a restaurant code in CPI_category_11.csv")
    return tuple((re.compile(pattern), code) for pattern, code in (section_overrides or {}).items())


def classify(product: str, section: str = "", *, sections: tuple[tuple[re.Pattern, str], ...] = (),
             names: tuple[tuple[re.Pattern, str], ...] = (),
             overrides: tuple[tuple[re.Pattern, str | None], ...] = (), is_bundle: bool = False) -> Classified:
    name, folded_section = fold(product), fold(section)
    if NON_CONSUMPTION.search(name):
        return Classified(None, "non_consumption")
    if ADDON.search(name):
        return Classified(None, "addon")
    if RAW.search(name):
        return Classified(None, "raw_food")
    by_name = {code for pattern, code in names if pattern.fullmatch(name)}
    if len(by_name) == 1:
        return Classified(by_name.pop(), "matched_by_provider_rule")
    if GOODS.search(name):
        return Classified(None, "goods")
    bundle = is_bundle or bool(BUNDLE.search(name) or BUNDLE_SECTION.search(folded_section))
    forced = {code for pattern, code in overrides if folded_section and pattern.search(folded_section)}
    if forced:
        if len(forced) > 1:
            return Classified(None, "ambiguous")
        code = forced.pop()
        if code is None:
            return Classified(None, "section_left_out")
        return Classified(None, "bundle") if bundle else Classified(code, "matched_by_section")
    named = [rule for rule in RULES if any(p.search(name) for p in rule.name)
             and not any(p.search(name) for p in rule.exclude)]
    if named and not all(rule.allow_bundles for rule in named) and bundle:
        return Classified(None, "bundle")
    if len(named) == 1:
        if named[0].code == "1111144" and NAMED_ICE_CREAM.search(name):
            return Classified("1111144", "matched_named_ice_cream")
        return Classified(named[0].code, "matched")
    if len(named) > 1:
        return Classified(None, "ambiguous")
    if bundle:
        return Classified(None, "bundle")
    by_section = {code for pattern, code in sections if folded_section and pattern.search(folded_section)}
    if len(by_section) == 1:
        return Classified(by_section.pop(), "matched_by_section")
    return Classified(None, "ambiguous" if by_section else "unmatched")
