# Category 07 — transport

Code and daily CSVs use the same four groups. Data paths below are relative to
`InflationItems/Datas/07_Transport/`; code paths are relative to this directory.

| Group | Code | Daily data |
|---|---|---|
| Fuel and tariffs | `FuelAndTariffs/` | `FuelAndTariffs/<Source>/` |
| Vehicle prices | `VehiclePrices/` | `VehiclePrices/<Source>/` |
| Public passenger transport | `PublicTransportation/` | `PublicTransportation/<Source>/` |
| Other transport services | `Services/` | `Services/<Source>/` |

The grouping keeps the existing fuel/public-tariff series together. Each
provider retains its own source folder; the move does not change observations,
dates, product names, prices or subcategory codes.

| Source | Entry point | CSV folder |
|---|---|---|
| EPDKPetrol, EPDKLPG, ZES, Trugo, KGM, IETT, EGO, ESHOT, TUHIM | `FuelAndTariffs/run_tariffs.py` | `FuelAndTariffs/<Source>/` |
| Opet, PetrolOfisi | `FuelAndTariffs/<Source>/scraper.py` | `FuelAndTariffs/<Source>/` |
| Toyota, Renault, Hyundai, Honda, Mondial, Decathlon, Salcano, Lastikcim, Euromaster | `VehiclePrices/run_prices.py` | `VehiclePrices/<Source>/` |
| Akakce, Arabam | `VehiclePrices/akakce_scraper.py`, `VehiclePrices/arabam_scraper.py`; daily publishing through the automation adapter | `VehiclePrices/Akakce/`, `VehiclePrices/Arabam/` |
| Boat, Ferry, Minibus, Taxi, Train | `PublicTransportation/<Source>/` | `PublicTransportation/<Source>/` |
| MetroTurizm | `PublicTransportation/IntercityBus/metro_bus_scraper.py` | `PublicTransportation/IntercityBus/MetroTurizm/` |
| EnuygunDomestic, EnuygunInternational | `PublicTransportation/Flights/flight_quotes.py` | `PublicTransportation/Flights/<Source>/` |
| IKEA, EtasNakliyat | `Services/additional_services_scraper.py` | `Services/<Source>/` |
| EnuygunWindyCar | `Services/rental_quotes.py` | `Services/EnuygunWindyCar/` |
| IsikSurucu, TUVTURK, YurticiKargo | `Services/<Source>/scraper.py` | `Services/<Source>/` |

Daily files retain the format `source_YYYY-MM-DD.csv` and the columns
`product_name,price,category_number,sub_category_number`. The filename denotes
the observation day in Turkey. Source-specific validity dates, journey dates
and quote conditions are documented with each collector.

For usage and scope, see [fuel/tariffs](FuelAndTariffs/README.md),
[vehicle prices](../../Datas/07_Transport/ARAC_FIYATLARI_README.md),
[intercity buses](PublicTransportation/IntercityBus/README.md),
[flights](PublicTransportation/Flights/README.md),
[services and rental](Services/README.md), and
[shared tariff collectors](Services/_tariff_core/README.md).
[Automation](Automation/README.md) contains the server integration instructions.

Shared modules and `Automation/` are code support directories, not additional
data groups. Historical migration records preserve their original paths as
evidence; they are not instructions to write new files to those paths.
