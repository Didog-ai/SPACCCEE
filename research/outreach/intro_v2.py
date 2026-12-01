"""Intro email v2 (approved pitch, 1 Dec 2026): problem-led, short, scarcity, risk reversal.

Writes research/outreach/intro_v2.json with one email per prospect that has an email address.
The range-proposal PDF is attached by hand in Outlook (the connector cannot attach files).
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SIG = ["Div Bedi", "Pinnacle Fabrications · Pinnacle Trailers", "Div@pinnaclefabrications.com"]
OPT_OUT = "If you'd rather not hear from us, just reply \"unsubscribe\" and we won't email you again."
CC = ["Darpan@pinnaclefabrications.com"]
ASK = "Worth 20 minutes on Wednesday 9 or Thursday 10 December to see if the numbers stack up?"
RISKS = ("factories that close for weeks around Chinese New Year, galvanising that varies batch to batch, "
         "deposits paid months before stock lands, and a supply chain exposed to every tariff fight and trade dispute China is in.")
PROOF_AU = "That's why dealers in Queensland and Victoria have already moved volume to us."
PROOF_NZ = ("That's why dealers in Queensland and Victoria have already moved volume to us, "
            "and why we're now bringing Pinnacle Trailers to New Zealand.")
BULLETS_AU = [
    "Landed below comparable Chinese trailers",
    "Certified steel and welds, with mill certificates on every batch",
    "ADR-approved drawbars and CTA-approved couplings to 3500 kg",
    "No deposit: you pay as the trailers sell",
]
BULLETS_NZ = [
    "Landed below comparable Chinese trailers",
    "Certified steel and welds, with mill certificates on every batch",
    "ADR-approved drawbars and CTA-approved couplings to 3500 kg, with VINs and the build documents your NZ certifier needs",
    "No deposit: you pay as the trailers sell",
]
BULLETS_FLEET = [
    "Fleet pricing, landed below comparable Chinese trailers",
    "Certified welds and heavy hot-dip galvanising, so fewer repairs between hires",
    "ADR-approved drawbars and CTA-approved couplings to 3500 kg, with VINs and NZ certification documents",
    "Spare parts shipped in the same container",
]
BULLETS_BUILDER = [
    "Galvanised chassis, drawbars, cages and sub-assemblies built to your drawings",
    "Certified steel and welds, with mill certificates on every batch",
    "ADR-approved drawbars and CTA-approved couplings to 3500 kg",
    "Supplied unbranded, so your own line stays yours",
    "Mixed containers: components and complete standard trailers together",
]
SCARCE_NEW = "We're only taking on a limited number of new partners this quarter, and we'd like {short} to be one of them."
SCARCE_REGION = ("We only partner with a limited number of dealers in each region, so our partners never compete with each other. "
                 "{region} is still open.")
SCARCE_BUILDER = "We're allocating fabrication capacity for the first half of 2027 and have room for two builder partners {region}."

# id: (market, kind, opener, scarcity, range_line) ; kind: import | conditional | fleet | builder
PLAN = {
    "wide-bay": ("QLD", "import", "You source globally and assemble in Gin Gin, so you're carrying the same risks as every dealer on a Chinese supply line: ",
                 ("region", "The Wide Bay region"), "your 8x5 tipping cage and ATV trailers"),
    "toowoomba-trailers": ("QLD", "import", "You carry an imported range alongside your Australian-made and custom builds, so that part of your yard carries the same risks as every dealer on a Chinese supply line: ",
                           ("region", "The Darling Downs"), "your galvanised box, plant and tipper trailers"),
    "stonegate": ("QLD", "conditional", "Most trailers sold in Australia now come out of China. If part of the Stonegate range does too, you're carrying the same risks as every brand on a Chinese supply line: ",
                  ("new", None), "your box, cage, tandem and tradesman trailers and ute trays, built under the Stonegate brand if you prefer"),
    "trailers-down-under": ("QLD", "conditional", "Most trailers sold in Australia now come out of China. If part of your range does too, you're carrying the same risks as every dealer on a Chinese supply line: ",
                            ("new", None), "your galvanised box and cage trailers, car carriers and tippers"),
    "budget-trailers": ("QLD", "conditional", "Most trailers sold in Australia now come out of China. If any of your standard sizes do too, you're carrying the same risks as every dealer on a Chinese supply line: ",
                        ("region", "Townsville"), "your standard galvanised and tandem trailers"),
    "the-trailer-shop": ("QLD", "conditional", "Most trailers and trailer kits sold in Australia now come out of China. If yours do too, you're carrying the same risks as every dealer on a Chinese supply line: ",
                         ("region", "Bundaberg"), "flat-pack box trailers, chassis and tipper bodies to go with the parts and kits you already sell"),
    "lucca-trailers": ("NZ", "import", "Your trailer parts are made in China and assembled in New Zealand, so you're carrying the same risks as every dealer on a Chinese supply line: ",
                       ("region", "The upper North Island"), "your single and tandem galvanised trailers and transporters"),
    "trade-tested": ("NZ", "conditional", "Most trailers sold in New Zealand now come out of China. If yours do too, you're carrying the same risks as every importer on a Chinese supply line: ",
                     ("new", None), "the cage and box trailers your customers buy online"),
    "auto-trailer": ("NZ", "conditional", "Most trailers sold in New Zealand now come out of China. If part of your range does too, you're carrying the same risks as every dealer on a Chinese supply line: ",
                     ("region", "The Waikato"), "galvanised box, cage and tandem trailers to sit alongside your GT range"),
    "farmlands": ("NZ", "conditional", "Most farm and utility trailers sold in New Zealand now come out of China. If the ones your members buy do too, they're carrying the same risks as every buyer on a Chinese supply line: ",
                  ("new", None), "farm, quad and stock trailers for your stores"),
    "hirepool": ("NZ", "fleet", "Most hire trailers in New Zealand now come out of China, and fleets know the pattern: rust, cracked welds, repairs between hires and trailers replaced sooner than planned. On top of that comes the supply risk: ",
                 ("new", None), "the cage, furniture, standard and transport trailers you hire out"),
    "hireace": ("NZ", "fleet", "Most hire trailers in New Zealand now come out of China, and one-way hire finds every weak weld: rust, cracks, repairs between hires and trailers replaced sooner than planned. On top of that comes the supply risk: ",
                ("new", None), "the box, cage and furniture trailers you hire out"),
    "austrailers": ("QLD", "builder", "Austrailers builds Australian-made trailers at factory-direct prices, and cheap imports keep pushing the price floor down. The builders holding their margin are adding capacity without adding welders.",
                    ("builder", "in Brisbane"), "galvanised chassis and entry-level box trailers that could suit your workshop"),
    "australia-pacific-trailers": ("QLD", "builder", "Busy periods are where trailer builders lose the most jobs: the work is there, but the welders aren't. The builders growing fastest are adding fabrication capacity without adding staff.",
                                   ("builder", "in South-East Queensland"), "galvanised chassis and machinery trailers that could suit your workshop"),
    "sunshine-coast-trailers": ("QLD", "builder", "Sunshine Coast Trailers has built trailers since 1972. The builders holding their margin against cheap imports are buying in standard frames and spending their own labour on custom work.",
                                ("builder", "on the Sunshine Coast"), "galvanised chassis and standard box trailers that could suit your workshop"),
    "topline-trailers": ("QLD", "builder", "Topline designs and builds custom trailers in Logan. Custom work pays best, but standard frames eat workshop hours.",
                         ("builder", "in Logan and the Gold Coast"), "galvanised chassis and standard sizes that could suit your workshop"),
    "kea-trailers": ("NZ", "builder", "Kea is New Zealand's leading light-trailer builder, and demand doesn't wait for welders. The builders holding their margin are adding fabrication capacity without adding staff.",
                     ("builder", "in New Zealand"), "galvanised chassis and sub-assemblies that could suit your workshop"),
    "prescott-trailers": ("NZ", "builder", "Your site says it's almost impossible to build a trailer solely from NZ components. We make the galvanised parts that are hardest to source well.",
                          ("builder", "in the Bay of Plenty"), "galvanised chassis, drawbars and sub-assemblies that could suit your workshop"),
    "trailerworx": ("NZ", "builder", "TrailerWorx builds fully welded galvanised trailers in Dairy Flat. Custom work pays best, but standard frames eat workshop hours.",
                    ("builder", "in Auckland"), "galvanised chassis and standard sizes that could suit your workshop"),
}

# Added 1 Dec 2026 after the email search (send Tue 8 Dec, so meetings move a week later)
LATE_ASK = "Worth 20 minutes on Wednesday 16 or Thursday 17 December to see if the numbers stack up?"
PLAN.update({
    "taylors-trailers": ("QLD", "import", "Your affordable box-trailer line sits alongside your own Cairns-built trailers. If that value line comes out of China, it carries the same risks as every dealer on a Chinese supply line: ",
                         ("region", "Far North Queensland"), "the value box trailers and galvanised boat trailers you already sell"),
    "dalby-trailers": ("QLD", "conditional", "Most trailers sold in Australia now come out of China. If your sales and hire stock does too, you're carrying the same risks as every dealer on a Chinese supply line: ",
                       ("region", "The Western Downs"), "your galvanised cage, ATV and tipper trailers"),
    "titanium-trailers": ("QLD", "conditional", "Most trailers, trays and canopies sold in Australia now come out of China. If part of your range does too, you're carrying the same risks as every dealer on a Chinese supply line: ",
                          ("new", None), "the trailers and ute trays you sell across your four branches"),
    "tuff-trailers-nz": ("NZ", "conditional", "Most trailers sold in New Zealand now come out of China. If part of your range does too, you're carrying the same risks as every dealer on a Chinese supply line: ",
                         ("new", None), "your fully welded galvanised box and cage trailers"),
    "power-farming": ("NZ", "conditional", "Most farm and utility trailers sold in New Zealand now come out of China. If the trailers your dealers sell do too, they're carrying the same risks as every dealer on a Chinese supply line: ",
                      ("new", None), "a farm and plant trailer range your 21 dealerships could sell"),
    "hans-trailers": ("QLD", "builder", "Hans has built trailers in Queensland for 60 years and offers contract manufacturing itself. When your own workshop is full, our factory can be the overflow.",
                      ("builder", "in South-East Queensland"), "galvanised chassis and sub-assemblies that could suit your workshop"),
})
LATE = {"taylors-trailers", "dalby-trailers", "titanium-trailers", "tuff-trailers-nz", "power-farming", "hans-trailers"}
GREET = {"australia-pacific-trailers": "Hi Daniel,", "power-farming": "Hi Mark,"}


def esc(s):
    return html.escape(s, quote=False)


def build(p):
    market, kind, opener, (skind, region), rng = PLAN[p["id"]]
    short = p["company"].split(" (")[0]
    greet = GREET.get(p["id"], f"Hi {short} team,")
    if kind == "builder":
        intro = ("I'm Div Bedi from Pinnacle Fabrications. We run our own steel fabrication factory in India and supply "
                 "trailer businesses in Australia" + (" and now New Zealand." if market == "NZ" else "."))
        paras = [opener, intro]
        bullets = BULLETS_BUILDER
        lead = "What we can take off your workshop:"
        subject = f"Extra fabrication capacity for {short} in 2027"
    else:
        paras = [opener + RISKS, PROOF_NZ if market == "NZ" else PROOF_AU]
        bullets = BULLETS_FLEET if kind == "fleet" else (BULLETS_NZ if market == "NZ" else BULLETS_AU)
        lead = "Pinnacle Trailers are built in our own factory in India:"
        subject = (f"{short}: a stronger hire fleet without the China risk" if kind == "fleet"
                   else f"{short}: before Chinese New Year shuts your supply")
    scarce = {"region": SCARCE_REGION.format(region=region or ""), "new": SCARCE_NEW.format(short=short),
              "builder": SCARCE_BUILDER.format(region=region or "")}[skind]
    attach = f"I've attached a range proposal built around {rng}. {LATE_ASK if p['id'] in LATE else ASK}"
    text = "\n\n".join([greet, *paras, lead + "\n" + "\n".join(f"- {b}" for b in bullets), scarce, attach,
                        "Kind regards,\n" + "\n".join(SIG), OPT_OUT])
    body = (f"<p>{esc(greet)}</p>" + "".join(f"<p>{esc(x)}</p>" for x in paras)
            + f"<p>{esc(lead)}</p><ul>" + "".join(f"<li>{esc(b)}</li>" for b in bullets) + "</ul>"
            + f"<p>{esc(scarce)}</p><p>{esc(attach)}</p>"
            + "<p>Kind regards,<br>" + "<br>".join(esc(x) for x in SIG) + "</p>"
            + f"<p><i>{esc(OPT_OUT)}</i></p>")
    return {"id": p["id"], "market": market, "to": p["email"], "cc": CC, "subject": subject, "html": body, "text": text,
            "words": len(text.split()), "attach": f"Pinnacle-Trailers-Range-{p['id']}.pdf",
            "attach_path": str(ROOT / market.lower() / "out" / "catalogues" / f"Pinnacle-Trailers-Range-{p['id']}.pdf")}


def main():
    out = []
    for market in ("qld", "nz"):
        for p in json.loads((ROOT / market / "prospects.json").read_text())["prospects"]:
            if p.get("email") and p["id"] in PLAN:
                out.append(build(p))
    (ROOT / "outreach" / "intro_v2.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(len(out), "emails;", "words:", sorted(e["words"] for e in out))


if __name__ == "__main__":
    main()
