# Validating the basket codes

The same method as group 05 (`05_Furnishings/coicop/validation/README.md`): how often a product gets the wrong code, and how often a product that belongs to a basket item gets 0, measured on a sample coded independently against `../mapping_guide.md` and weighted back to the whole catalogue.

## Method

1. Population. Every product of one run of the 14 scrapers on 2026-10-30, with the site category each was listed under (`COICOP_AUDIT` set): 3,571 distinct products.
2. Sample. `sample.py --per-code 30 --per-store-zero 10`: each of the six items is a stratum of 30 products, and the products given 0 form one stratum per source, up to 10 each. 275 products from 20 strata.
3. Gold codes. Two labellers coded every sampled product independently from the source, site category and product name, with the mapping guide and the basket list; they did not see the rules, the rules' answers or the strata. A third labeller decided where they disagreed. All three were language-model passes working from these instructions; no person checked the gold codes.
4. Measurement. `validate.py` compares the rules with the gold codes; each product counts with weight stratum size / products drawn, and the 95% intervals come from a bootstrap within strata.

## Results (2026-10-30)

The labellers agreed on 271 of 275 products (98.5%, kappa 0.98). The four disagreements were Captain Black's Compact, King Size and two Slims lines on the cigarette lists; the third labeller gave 0, filter-tipped cigarillos rather than cigarettes.

| | Checked | Standing for | Accuracy | False match | Missed | Zero share, rules / gold |
|---|---|---|---|---|---|---|
| All sources | 275 | 3,571 | 98.6% (97.2-99.6) | 1.8% (0.4-3.6) | 0.0% | 21.1% / 22.5% |
| Tobacco lists | 40 | 386 | 87.0% (74.0-96.8) | 13.3% (3.3-26.7) | 0.0% | 2.6% / 15.6% |
| Drinks | 235 | 3,185 | 100.0% | 0.0% | 0.0% | 23.4% / 23.4% |

The only errors are the four Captain Black products, coded 0230101 by the cigarette-list rule; on 2026-10-30 the four cigarette lists that carry Captain Black have 26 such rows. In drinks no sampled product was wrong; with 235 products checked that bounds the error rate at roughly 1% rather than proving it is zero. Drinks are easy for the rules because almost every source lists products under a drink type and the type in the name rarely contradicts it.

After the measurement Captain Black's lines were settled as cigarillos (0) and a rule was added for them; it changes those 27 products and nothing else in the run. On the same sample the corrected rules agree with every gold code, but that is not a fresh measurement: a second round would need a new sample that leaves out these 275 products (`--exclude`).
