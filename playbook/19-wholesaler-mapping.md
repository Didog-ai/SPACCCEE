# 19 — Mapping trailer wholesalers and their retailers (Dec 2026)

**Strategy (owner):**
1. Win retailers directly with better terms, a better trailer and reliable delivery.
2. The big wholesalers who supply those retailers lose volume and come to us for 10+ containers a month.
3. Repeat with several wholesalers.

## Government data: what exists
| Source | What it shows | Limits |
|---|---|---|
| **RAV public search** (rover.infrastructure.gov.au/RAVPublicSearch) | Every trailer supplied in Australia since RVSA must be on the RAV, including low-ATM trailers from 1 Jul 2023. Look up one VIN to see make, model, approval and (for type approvals) the approval holder = the importer or manufacturer responsible | **One VIN at a time; no bulk list or download.** Individuals' names on concessional entries are hidden |
| **BITRE monthly RVSA statistics** (bitre.gov.au) | Monthly RAV entries by vehicle class; trailer and caravan tables; type-approval entries by class, make and model (XLSX) | Totals by make/brand, not by wholesaler or retailer. Site refused downloads from the cloud session (Dec 2026); download from a normal browser |
| VIN itself | First 3 characters (WMI) identify the maker; Chinese-built trailers usually start with **L** | Points to the factory, not the Australian wholesaler |

There is **no public government list of who imported which trailers**. The map has to be built.

## Method to build the map
1. **Brand ranking:** download the BITRE XLSX files (last 12 months). Rank trailer makes by RAV entries. The biggest makes are the big wholesalers' brands.
2. **Retailer stock:** for each region, list retailers and the brands they stock (websites, yard visits, Gumtree/Carsales ads). Record VINs where shown.
3. **VIN → holder:** look up 30–50 VINs on the RAV search. The approval holder is the wholesaler/importer behind the retailer. The WMI shows whether it is made in China.
4. **Build the table:** wholesaler → brands → retailers → region → estimated volume (BITRE).
5. **Target:** pick the 2–3 wholesalers with the most retailers and the most Chinese-made stock. Approach their retailers first.

## Caution
- Retailers may have supply agreements with the wholesaler. Pitch **"add our range"** before "switch".
- Don't disparage the wholesaler. Compete on terms, delivery and build quality.

---

## Results — BITRE data, 12 months to Nov 2026
Source: BITRE "Road vehicle entry and recall statistics" XLSX, Nov 2026 issue, tables 39–42 (owner downloaded the files). Full ranking: `data/trailer-makes-12m-to-nov2026.csv`.

**Market size:** about 128,000 very-light and light trailers (not caravans) entered on the RAV in 12 months, about 10,600 a month. About 23% come from small makers, which BITRE groups as "Other makes".

### Top trailer brands (very light + light + medium, last 12 months)
| # | Make | 12 months | Per month | Nov 26 vs Nov 25 | What they are (from web checks) | Play |
|---|---|---|---|---|---|---|
| 1 | Stonegate Industries | 14,220 | ~1,185 | 1,210 vs 1,147 | QLD; sells through its own 5 warehouses (Brisbane ×2, Toowoomba, Gold Coast, Melbourne) | **Direct buyer**, not a bypass target: it is its own retailer |
| 2 | Victorian Trailers | 10,161 | ~847 | 733 vs 964 ↓ | Melbourne maker; wholesales to **agents in every state**; says 80% made in Australia | **Classic squeeze target**: map its agents |
| 3 | Telwater | 5,145 | ~429 | ↑ | Boat builder (boat trailers) | Skip (boat channel) |
| 4 | Century Trailers | 5,087 | ~424 | 392 vs 452 ↓ | Says it sold 8,000+ trailers last year; one forum comment says China-made, assembled in Australia (unverified) | **Squeeze target**: map dealers |
| 5 | Bigman Trailer | 3,366 | ~280 | 292 vs 4 ↑↑ | VIC; 5 own stores plus dealers in NSW/TAS/WA; fast growth | Direct buyer and supplier pitch |
| 6 | John Papas Trailers | 2,783 | ~232 | 28 vs 231 ↓↓ | Sydney | Volume collapsing: a supplier problem? **Approach now** |
| 7 | T & J Trailers | 2,698 | ~225 | 78 vs 0 | Unknown; 1,538 this year, new entrant | Identify via VIN |
| 8 | Superior Trailers | 2,642 | ~220 | ↑ | Brisbane | Identify dealers |
| 9 | MW Manufacturing | 2,590 | ~216 | ↑ | Likely boat trailers | Check |
| 10 | King Kong Trailers | 2,510 | ~209 | 186 vs 92 ↑ | Sold via Digger King (Murwillumbah NSW) and others | Map dealers |
| 11 | Dunbier | 2,463 | ~205 | — | Boat trailers | Skip |
| 12 | Cruiser Trailer And Chassis | 2,370 | ~198 | ↑ | Unknown | Identify via VIN |
| 13 | Coastmac | 2,326 | ~194 | ↓ | QLD boat trailers | Skip |
| 15 | Basic Trailers | 1,810 | ~151 | — | Unknown | Identify |
| 16 | **Zhenjiang – SWT Metal Products** | 1,616 | ~135 | 164 vs 104 ↑ | **Chinese factory** (5,000+ trailers a year, exports to Oceania). An Australian importer resells them | **Displace China**: find the importer from VINs on retailer stock |
| 17 | Modern Trailers | 1,457 | ~121 | — | Unknown | Identify |
| 18 | Titanium | 1,436 | ~120 | ↑ | QLD | Map |
| 19 | NBT Trailers | 1,431 | ~119 | ↑ | Unknown | Identify |
| — | Oriental Shimao Group | 222 | ~19 | ↑ | Chinese factory | Displace China |

(Vawdrey, Maxitrans and Bruce Rock are semi-trailers, so they are excluded.)

### What the data says
1. **Two kinds of "big player":**
   - **Vertically integrated** (Stonegate, Big Man) own their yards, so there are no retailers to squeeze. Pitch them as **direct buyers**. Stonegate alone is ~1,200 trailers a month.
   - **Wholesale-to-agent** (Victorian Trailers, Century, probably King Kong and Superior) fit the owner's squeeze strategy exactly.
2. **Chinese factories register under their own name** (Zhenjiang SWT, Oriental Shimao). Their Australian importers are the easiest to displace on delivery reliability and service.
3. **Declining brands are buying signals:** John Papas (−88% Nov vs Nov), Victorian Trailers (−24%), Century (−13%). A falling RAV count often means a supply problem.
4. **Big-box retail:** Bunnings sells Trailers 2000 and Swiftco; Mitre 10 sells Willsandco. One national retailer can replace ten small ones.
5. BITRE gives **no state split and no retailer names**. Retailer mapping still needs dealer lists and VIN lookups.

### Next actions
1. **This week:** list Victorian Trailers' and Century's agents/dealers (websites, Google Maps, Onlytrailers dealer pages). Visit or call 10 of them with the retailer offer.
2. **VIN sweep:** collect 30 VINs from Onlytrailers/Gumtree listings and check each on the RAV search. Note WMI (`L` = China) and approval holder for Zhenjiang SWT, T&J, Cruiser, Basic, Modern and NBT.
3. **Direct pitch:** Stonegate, Big Man and John Papas. Offer a container trial on our standard terms.
4. **Monthly:** download each new BITRE XLSX and track whether target brands fall as our retailer wins rise.

---

## Every segment — "we can make them all" (added 30 Dec 2026)
All trailer types on the RAV, 12 months to Nov 2026: about **188,000 a year (~15,700 a month)**. 267 named makes are listed in `data/all-trailer-makes-12m-to-nov2026.csv`, each with a type tag.

| Segment | Units / 12 months | Named makes | Biggest makes |
|---|---|---|---|
| Very light + light (box, tradie, tipper, car, plant) | ~127,800 | 147 | Stonegate, Victorian Trailers, Century, Big Man, John Papas |
| Boat trailers | ~16,000 (named makes) | 7+ | Telwater 429/mo, MW Manufacturing 216 (check), Dunbier 205, Coastmac 194, Easytow 88, Ausmarine 57, Precision 29 |
| Medium (2–4.5 t ATM: plant, flat-top, tiny-home, horse floats) | ~5,500 | 100 | Century, BTH, Sureweld, Ox, FWR, Wrangler, Cruiser, UTF |
| Caravans + campers | ~40,900 | 53 | Jayco 449/mo, Regent 258, Austrack 258, Ezytrail 198, Market Direct 197, Crusader 103, Stoney Creek 88 |
| Heavy (semi, dog, tipper, low-loader) | ~14,600 | 49 | Vawdrey 151/mo, Maxitrans 100, Bruce Rock 48, Jamieson 37, Howard Porter 36, AAA 35, CIMC 34 |
| Horse floats | ~860 (named) | 5 | Regency (1 → 70 in Nov), Peaceland, Imperial |
| Chinese factories under own name | ~1,900 | 4 | Zhenjiang SWT, Oriental Shimao, Zhengqi, Jinan Aoxiang |

### What we offer each segment
| Segment | What we ship | Who to pitch | Note |
|---|---|---|---|
| **Boat trailers** | Galvanised flat-pack boat trailers, or **frames/kits** for boat builders | **Telwater** (Quintrex/Stacer boats: own trailers, ~430/mo), Dunbier, Coastmac, Easytow, Ausmarine. Boat dealers are the retailers to bypass | Hot-dip galv is essential (salt water). Boat builders buy as OEM, so it's a contract-supply sale, not retail |
| **Caravans/campers** | **Chassis + drawbars** (our existing caravan-chassis plan), camper bodies-in-white | Jayco, Regent, Crusader, Supreme, Leader, New Age: local builders who buy chassis | Austrack, Ezytrail and Market Direct are widely reported as China-built. Confirm with VINs (`L` prefix) and pitch them as a non-China second source |
| **Heavy / semi** | Not whole trailers. Fabricated **sub-assemblies**: tipper bodies, chassis rails, landing-leg brackets, mudguard sets, toolboxes, headboards | Vawdrey, Maxitrans, Bruce Rock, Howard Porter, AAA, FWR, Krueger | Big, steady OEM volume; needs ISO 9001 and weld procedures (see 15-becoming-a-supplier). CIMC is Chinese, so its buyers are China-displacement targets |
| **Medium / plant** | Plant trailers, flat-tops, tiny-home chassis | Hire companies (via dealers), Sureweld, Ox, FWR, UTF; Oz Tiny Homes / Expanda chassis | Higher value per unit, fewer per container |
| **Horse floats** | Float chassis + frames | Regency (fast growth), Peaceland, Imperial | Small market but high value |
| **Box/utility** | Full flat-pack trailers | See the table above | Core business |

### Priority order (volume × ease)
1. **Box/utility squeeze:** Victorian Trailers and Century agents; direct pitch to Stonegate, Big Man, John Papas.
2. **Boat:** Telwater, Dunbier, Coastmac. About 800 units a month between them, and galvanised flat-pack suits our model.
3. **Caravan chassis:** Jayco, Regent, Crusader, plus China-built camper brands looking for a second source.
4. **Heavy sub-assemblies:** Vawdrey and Maxitrans once ISO 9001 is in place.
5. Medium, plant and horse floats as add-ons in mixed containers.
