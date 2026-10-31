# Mapping guide: alcoholic drinks and tobacco to TÜİK 2026 basket items

This guide defines which basket item a product of group 02 belongs to. `rules.py` implements it, and the validation sample is labelled against it. Codes and item names are from TÜİK's 2026 CPI basket (CPI methodological notes, Appendix 1); `basket_2026.csv` holds all 428 items, 6 of them in group 02.

## Principle

The same as group 05 (`05_Furnishings/coicop/mapping_guide.md`): a product gets the basket item that matches it, as long as the match is not far-fetched. When the basket has no item for the exact product, the closest item in the same subclass (5 digits) is used. It gets 0 only when nothing in the basket is a sensible stand-in. Group 02 is small, so most products outside the six items get 0: the basket has no item for gin, rum or liqueurs, and none for tobacco other than cigarettes.

`sub_category_number` is the 7-digit item code, `category_number` its first two digits; 0 in both when there is no item.

## Items

| Code | Item | Subclass weight | Includes |
|---|---|---|---|
| 0211001 | Raki | 02110: 0.2781 | raki of every brand and size, including aged and special series (Yeni Rakı, Tekirdağ, Efe, Beylerbeyi, Altınbaş and others) |
| 0211002 | Vodka | 02110 | vodka, flavoured vodka (Absolut Citron, Smirnoff flavours) |
| 0211006 | Whisky | 02110 | Scotch, Irish, American (bourbon, Tennessee), Canadian and Japanese whisky, blends and single malts, whiskies finished in other casks (stout, rum, wine cask); flavoured whiskies the site lists as whisky |
| 0212101 | Wine | 02121: 0.0478 | red, white, rosé and orange wine, sweet and semi-sweet wine, natural wine, late harvest and dessert wine, fortified and liqueur wines (port, likör şarabı), fruit wine; sparkling wine, champagne, prosecco, cava and asti |
| 0213001 | Beer | 02130: 0.2718 | lager, pilsner, ale, stout, wheat beer, malt drinks sold as beer, alcohol-free and low-alcohol beer, radler; cans, bottles, kegs and multipacks |
| 0230101 | Cigarettes | 02301: 2.1572 | packs of factory-made cigarettes of every length and type (slims, long, menthol capsule) |

Weights are per subclass; the basket gives none per item. 02's total is 2.7549, so cigarettes are 78% of the group.

## No item (0)

- Spirits other than raki, vodka and whisky: gin, tequila, mezcal, rum, cognac and brandy, grappa, sake, absinthe, ouzo and düziko.
- Liqueurs and aperitifs, including whisky liqueurs (Baileys, Jägermeister, Aperol, Kahlúa, cream liqueurs), vermouth (Martini Bianco, Rosso, Extra Dry), sambuca.
- Ready-to-drink alcoholic mixes (Volim, Holidays), cocktails, and drinks served in bars or restaurants.
- Tobacco other than cigarettes: rolling tobacco (sarmalık tütün, Marlboro Roll, Camel Yellow 100 g), cigars, cigarillos (Captain Black's Compact, King Size and Slims lines, though the lists show them among cigarettes), pipe and water-pipe tobacco, rolling papers and filters.
- Packages of several different bottles priced together (IyiSarap's bundles).
- Equipment and ingredients for making or serving drinks: raki and liqueur kits, essences, flavourings, oak chips, glasses, carafes, serving dishes (all of Butikicki's catalogue).

## How the site category is used

Most sources list products under a drink type (a page, a table heading or a product type field). The type in the product's name decides first, so a gin listed on a vodka page is still gin; when the name does not say, the site category decides. Products named only by brand ("Baileys Original", "Luc Belaire Gold") take the category they are listed under.

## Decisions

Taken on 2026-10-30:

| Case | Code | Before |
|---|---|---|
| Sparkling wine, champagne, prosecco | 0212101 | 0 in HaberGazetesi, KarekodMigros and TekelList, 0212101 in IyiSarap and AlkolFiyatlari |
| Butikicki stays a source; none of its products has an item | 0 | 0 |
| A product without an item | 0 in both columns | `02, 0` in Esra's and Muzaffer's sources |
| Captain Black's filter cigarillos on the cigarette lists | 0 | 0230101 in AntalyaHurses, KarekodSigara, MilliGazete and RizeTakip |
