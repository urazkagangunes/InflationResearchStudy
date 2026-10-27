# TÜİK basket codes for group 06

Every scraper in `06_Health` writes four columns, the same as group 05:

```
product_name,price,category_number,sub_category_number
REMERON 30 MG 14 FTB,177.53,06,0611101
"BT, Abdomen - üst, kontrastsız (BT100000)",566.5,06,0641001
Diş Çekimi,2475.0,0,0
```

(Selcukecza, KSHFT and ido_org, 2026-10-27 test run.)

`sub_category_number` is the product's item in TÜİK's 2026 CPI basket (CPI methodological notes, Appendix 1), with its leading zero; `category_number` is its first two digits; a product the basket has no item for gets 0 in both. `mapping_guide.md` says which product belongs to which item.

## How a code is chosen

`coicop.codes(name, category, store)` returns the pair; `coicop.row(name, price, category, store)` returns a CSV row in `coicop.FIELDS` order. The engine is the one in `05_Furnishings/coicop` (same normalisation, rule format and audit), with its own `rules.py` and `basket_2026.csv` copy:

- Shops and private price lists: `rules.py`, ordered rules, the first match wins; the scraper passes the site category the product was listed under.
- The TTB tariff (`Kav_Ttb`) and the Health Ministry tariff (`KSHFT`): the service code at the end of the name, "Name (CODE)", decides through `tariff.py`, which follows the chapters of the tariff.
- The İDO dental tariff (`ido_org`): the scraper passes the tariff section, "4 Protez", and `tariff.dental_code()` codes it like the TTB dental chapters.
- `SgkKatilimPayi` writes its two items itself; every row is a copayment.

Scrapers find this folder by walking up from their own path:

```python
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402
```

## Validation (2026-10-27)

Method as in group 05: a stratified sample of the coded products, two independent labellers working from `mapping_guide.md` and the basket only, a third deciding their disagreements; the labellers were language-model passes, no person checked the gold codes. Round 1 measured the first rules on the five sources that existed; its errors and the adjudicator's notes were used to correct the rules and the guide. Round 2 measures the corrected rules on a fresh sample of all 19 sources that leaves out every round-1 product.

| Round | Sources | Sample | Population | Labellers agreed | Kappa |
|---|---|---|---|---|---|
| 1 | 5 | 384, 17 strata | 21,873 | 366 (95.3%) | 0.94 |
| 2 | 19 | 364, 24 strata | 23,322 | 361 (99.2%) | 0.99 |

| | Round | Accuracy | False match | Missed | Zero share, rules / gold |
|---|---|---|---|---|---|
| All sources | 1 | 97.4% (95.6-98.8) | 1.0% (0.1-2.7) | 2.1% (1.0-3.2) | 16.4% / 15.4% |
| | 2 | 97.7% (95.9-99.2) | 1.2% (0.1-3.1) | 1.5% (0.4-2.6) | 15.3% / 15.0% |
| Tariffs | 1 | 96.5% (94.0-98.3) | 1.5% (0.1-4.0) | 3.0% (1.5-4.6) | 22.3% / 20.9% |
| | 2 | 97.1% (94.6-99.0) | 1.4% (0.0-3.8) | 2.3% (0.6-4.2) | 21.9% / 21.1% |
| Shops and price lists | 2 | 99.0% (97.0-100.0) | 1.0% (0.0-3.0) | 0.0% | 0.3% / 1.3% |

The rules were not changed after round 2, so its figures hold for the rules as committed. Its 12 errors: aesthetic lifts in the TTB aesthetic chapter coded as surgery ("germe"), homeopathy and a colour vision test coded as examinations, family therapy given 0 instead of an examination, a wheelchair spare wheel coded as an aid, and missed items for a ureteral stent ("stent konması"), an antibiotic spacer placed in theatre, arteriography spelt without "y", cavernosography, canal dressing, occlusal grinding in the prosthetics section and TMJ mechanotherapy.

## Changing the rules

Change `rules.py` or `tariff.py`, then re-run the validation sample (`validation/`, method as in `05_Furnishings/coicop/validation/README.md`): a scrape with `COICOP_AUDIT=<dir>` collects every coded product, `validation/sample.py` draws the stratified sample, `validation/validate.py gold.csv` measures the rules against the gold codes.
