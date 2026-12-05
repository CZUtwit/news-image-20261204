#!/usr/bin/env python3
"""Render the Friday 4 December 2026 world-news front page (1024x1024 PNG).

Full-day edition: every pending result from the morning edition is now
settled (US jobs, F1 practice, chess Game 9, the CHORUS launch, the ICC
witness, Asia/US closes). Deterministic: fixed data, fixed layout, no
randomness, no network. Each story happened, or was first reported, on
Fri 4 Dec 2026 in some time zone; DATE CHECK lists what was kept out.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 235)
INK = (25, 25, 28)
NAVY = (18, 58, 105)
RED = (178, 40, 28)
GOLD = (176, 128, 8)
GREEN = (22, 105, 58)
GREY = (104, 99, 90)
RULE = (196, 188, 168)
CARD = (255, 253, 247)
SKY = (198, 222, 240)
DUSK = (52, 64, 96)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_I = "DejaVuSerif.ttf"  # no oblique sans on this box; serif reads as the italic voice

def F(name, size):
    return ImageFont.truetype(FD + name, size)

TIER_FILL = {
    "OFFICIAL": GREEN,
    "CONFIRMED": NAVY,
    "REPORTED": GOLD,
    "CLAIM": RED,
}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(s, font):
    return d.textlength(s, font=font)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, maxw, maxlines):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
            if len(lines) == maxlines:
                return lines
    if cur and len(lines) < maxlines:
        lines.append(cur)
    return lines

def para(x, y, s, font, maxw, maxlines, lh, fill=INK):
    ls = wrap(s, font, maxw, maxlines)
    for i, ln in enumerate(ls):
        text(x, y + i * lh, ln, font, fill)
    return y + len(ls) * lh

def fit(txt, maxw, start, bold=True):
    name = SANS_B if bold else SANS
    size = start
    while size > 5 and tw(txt, F(name, size)) > maxw:
        size -= 0.5
    return F(name, size)

def chip(x, y, label, fill, size=8.5):
    f = F(SANS_B, size)
    w = tw(label, f) + 10
    d.rounded_rectangle([x, y, x + w, y + size + 6], 3, fill=fill)
    text(x + 5, y + 3, label, f, (255, 255, 255))
    return w

def disc(cx, cy, r, big, small, fill):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=(255, 255, 255), width=2)
    text(cx, cy - 10, big, fit(big, 2 * r - 6, 14), (255, 255, 255), "ma")
    text(cx, cy + 5, small, fit(small, 2 * r - 5, 7), (255, 255, 255), "ma")

# ------------------------------------------------------------------ data
# (place, field, tier, badge_big, badge_small, title, body, source, scene,
#  region, map_xy, why)
MAIN = [
    ("KYIV", "WAR", "OFFICIAL", "14", "DEAD",
     "Kyiv mourns — then missiles again by night",
     "Flags half-mast Fri for Dec 2-3 strikes; prosecutors raise toll to 14 dead, 88 hurt. Evening ballistic attack kills 2 more, city says.",
     "Kyiv city admin; Reuters", "kyiv", "E. EUROPE", (0.555, 0.27),
     "Grief at noon, sirens by night: the war's rhythm in one day."),
    ("HORMUZ", "SHIPPING", "CLAIM", "3", "TANKERS?",
     "Iran: 3 more tankers mined in Hormuz",
     "IRGC says 3 tankers hit mines since Thu night, 2 turned back. No ship named; Reuters cannot verify. Brent fell anyway.",
     "IRGC via Reuters", "tanker", "MIDDLE EAST", (0.615, 0.42),
     "Six unnamed tankers in 4 days — a claim, labelled as one."),
    ("PAPUA", "UNREST", "OFFICIAL", "62", "DEAD",
     "Papua toll reaches 62 after days of unrest",
     "Police Fri: at least 62 dead (39 in Wamena), 69 hurt, 11,111 displaced since Tuesday's independence-anniversary protests.",
     "Indonesian police; Reuters", "papua", "SE ASIA", (0.845, 0.60),
     "A false dormitory rumour lit a region already on edge."),
    ("SEOUL-TOKYO", "TECH", "CONFIRMED", "-5.0%", "KOSPI",
     "AI sell-off: OpenAI stall, Nvidia delay",
     "WSJ: OpenAI revenue flat ~$50bn, ~20% under target. Kospi -5.01%, Nikkei -2.7%; Nvidia -7.8% on 10-Q delay.",
     "WSJ; exchanges; Semafor", "chart", "EAST ASIA", (0.815, 0.36),
     "Two AI doubts in one day repriced the whole trade."),
    ("WASHINGTON", "JOBS", "OFFICIAL", "-6K", "JOBS",
     "US loses 6,000 jobs; jobless rate 4.0%",
     "Nov payrolls -6k vs +86k expected; Sep-Oct revised down 78k. Jobless 4.0% as 178k left workforce.",
     "BLS; Reuters", "jobs", "N. AMERICA", (0.215, 0.34),
     "The last print before the Fed points both ways at once."),
    ("MUMBAI", "CENTRAL BANK", "OFFICIAL", "6.00%", "+50BP",
     "RBI hikes 50bp to 6.00%; Sensex shrugs",
     "Second straight hike beats 25bp consensus; stance stays tight. Sensex +0.52%; growth view raised to 7.5%.",
     "RBI; Reuters", "bank", "SOUTH ASIA", (0.665, 0.47),
     "Mumbai front-loads against inflation above its 6% ceiling."),
    ("PYONGYANG", "DIPLOMACY", "OFFICIAL", "DAWN", "HOME",
     "Kim home at dawn after first China state visit",
     "Private train crossed before sunrise Fri. KCNA: ties with Beijing at a 'new higher stage'.",
     "KCNA via Reuters", "train", "EAST ASIA", (0.795, 0.30),
     "Sanctioned and isolated, Pyongyang banks on Beijing."),
    ("SAROV", "DISASTER", "OFFICIAL", "5", "DEAD",
     "Blast at Russia's nuclear centre kills 5",
     "Moscow revealed Fri: powder blast Thu night in conventional shop. IAEA: no radiation leak.",
     "Rosatom; IAEA; Reuters", "factory", "E. EUROPE", (0.605, 0.22),
     "A sealed city, a terse statement, monitors watching the wind."),
    ("SYDNEY", "CYBER", "OFFICIAL", "14M", "RECORDS",
     "Woolworths: hackers reach 14m-record database",
     "Names, birth dates, addresses exposed; cards safe, firm says. Same day court: shoppers misled.",
     "Woolworths ASX filing; AAP", "lock", "OCEANIA", (0.885, 0.80),
     "Half a country's grocery data, one very bad Friday."),
    ("ROME", "LABOUR", "OFFICIAL", "24H", "STRIKE",
     "Italy stops: 24-hour general strike",
     "Grassroots unions halt trains and flights Fri; ~70,000 passengers hit. Protected bands only.",
     "MIT/ENAC; US Embassy", "strike", "EUROPE", (0.515, 0.37),
     "Low pay and job insecurity, answered with a full stop."),
    ("PARIS", "SANCTIONS", "CONFIRMED", "40", "NATIONS",
     "40 nations vow to board Russia's shadow fleet",
     "France and Britain win pledges for more boardings, plus sanctions on captains and insurers.",
     "AP; joint statement", "boarding", "EUROPE", (0.478, 0.30),
     "Every tanker that gets away pays for missiles — Kyiv."),
    ("MONTEVIDEO", "TRADE", "CONFIRMED", "4", "MEMBERS",
     "Milei takes Mercosur chair; Lula cries foul",
     "Argentina takes rotating presidency, pushing solo deals and EU pact. Lula: bloc at 'red line'.",
     "Reuters", "gavel", "LATIN AMERICA", (0.315, 0.78),
     "Four members, two trade doctrines, one gavel — broken."),
    ("CAPE CANAVERAL", "SPACE", "OFFICIAL", "12:55", "UTC",
     "Falcon 9 lifts Canada's CHORUS radar pair",
     "Radar pair deployed; booster lands on 15th flight. NROL-132 scrubbed Fri, now Saturday.",
     "SpaceX; VSFB", "rocket", "SPACE", (0.225, 0.42),
     "Eyes that see through cloud and dark, now in orbit."),
]

ALSO = [
    ("F1 Abu Dhabi: Norris FP2 1:25.178; Verstappen tops FP1 (FIA)", "MIDDLE EAST", "MOTORSPORT"),
    ("Chess G9 drawn in 41 moves; Sindarov leads 5.5-3.5 (FIDE)", "EUROPE", "CHESS"),
    ("Duterte trial: ex-UN rapporteur Alston testifies Fri (ICC)", "EUROPE", "JUSTICE"),
    ("Sara Duterte takes stand in own impeachment trial (Senate)", "SE ASIA", "IMPEACHMENT"),
    ("Bolton jailed 6 months, fined $2.25m over classified notes (court)", "N. AMERICA", "COURTS"),
    ("Seoul cuts Yoon's drone-case sentence 30 to 23 years (court)", "EAST ASIA", "COURTS"),
    ("Gambia marble vote Sat: 1,146,474 voters; Barrow seeks 3rd term (IEC)", "AFRICA", "ELECTION"),
    ("Philippines: LPA brings 50-100mm; classes suspended Fri (PAGASA)", "SE ASIA", "WEATHER"),
    ("Navy Day: Vikramaditya jets, MARCOS beach assault at Vizag (ENC)", "SOUTH ASIA", "DEFENCE"),
    ("Bitcoin closes $52,190; $50,100 intraday, lowest since Aug 2024 (Finnhub)", "GLOBAL", "CRYPTO"),
    ("Brent $91.3, -1.8% despite Hormuz claim; gold near $3,730 (Reuters)", "GLOBAL", "ENERGY"),
    ("ASX 200 +0.44% to 9,161.9 — seventh straight gain (ASX)", "OCEANIA", "MARKETS"),
    ("Hang Seng TECH widens 30 to 50 after Fri close (HSI Co)", "EAST ASIA", "MARKETS"),
    ("US sentiment 55.7 beats 53.2 forecast (Michigan prelim)", "N. AMERICA", "ECONOMY"),
    ("Trump at TSMC Arizona; $265bn US chip plan; Huang skips (AP)", "N. AMERICA", "TECH"),
    ("Hassett: breakeven ~40k jobs/mo; floats rate-cut idea (Fox)", "N. AMERICA", "ECONOMY"),
    ("Ukraine says it struck Dzerzhinsk munitions plant Fri (AP)", "E. EUROPE", "WAR"),
    ("Sumy drone kills 68-year-old cyclist, officials say (region)", "E. EUROPE", "WAR"),
    ("NROL-132 scrubbed Fri; new target Sat 11:48 PT (VSFB)", "SPACE", "SPACE"),
    ("Bayern 1-0 Paderborn: Olise 11' sends hosts top (Bundesliga)", "EUROPE", "FOOTBALL"),
    ("PSG win 2-0 at Toulouse with 10 men, 9 pts clear (Ligue 1)", "EUROPE", "FOOTBALL"),
    ("NBA Cup QFs Fri night US: 76ers-Hawks, Spurs-Mavs (NBA)", "N. AMERICA", "BASKETBALL"),
    ("Hanukkah begins: first candle lit Fri evening (AP)", "GLOBAL", "CULTURE"),
    ("Monash IVF confirms data breach Fri (ABC)", "OCEANIA", "CYBER"),
    ("Premier Investments -12.7% on weak sales (ASX)", "OCEANIA", "BUSINESS"),
    ("Modi begins Tirupati visit Fri (PIB)", "SOUTH ASIA", "POLITICS"),
    ("London publishes UK-EU reset legal texts Fri (Euronews)", "EUROPE", "DIPLOMACY"),
]

NUMBERS = [
    ("-6K", "US NOV PAYROLLS"),
    ("4.0%", "US JOBLESS RATE"),
    ("62", "PAPUA DEAD"),
    ("14M", "RECORDS EXPOSED"),
    ("6.00%", "RBI REPO RATE"),
    ("-5.01%", "KOSPI FRIDAY"),
]

TIMELINE = [
    ("01:50", "Kim home"),
    ("04:30", "RBI +50bp"),
    ("07:29", "Sarov told"),
    ("09:30", "F1 FP1"),
    ("12:55", "Falcon 9"),
    ("13:30", "US jobs -6k"),
    ("14:00", "Chess G9"),
    ("20:02", "NROL scrub"),
]

DATE_EARLIER = ("Kyiv strikes Dec 2-3 (Fri mourning + toll update counted) · Hormuz Tue claim, "
                "Glasgow hit Wed (Fri claim counted) · Sarov blast Thu night (revealed Fri) · "
                "NSA quantum warning Thu · Huang Senate hearing Thu · Trump-Warsh call Dec 3 · "
                "Rajya Sabha Dec 3 · Chess G8 Dec 3 · EU Meta Dec 3 · Nepal Dec 3 · Sudan drones Dec 1-2")
DATE_FUTURE = ("Gambia votes Sat · F1 qualifying Sat, race Sun · NROL-132 Sat · Chess G10 Sun · "
               "Duterte witness 3 Mon · Hasan execution Sat · Fed decision Wed Dec 9 · Nvidia 10-Q due Dec 9")
DATE_HOUR = ("Day certain, hour not pinned: UK-EU legal texts · "
             "PNG landslide reports mirror 2024 Yambali — held out pending confirmation")
WHY_LINE = ("A jobs shock in Washington, an AI sell-off from Seoul to New York, and missiles over a mourning Kyiv: "
            "Friday repriced risk while the war kept its own timetable.")

# ---------------------------------------------------------------- scenes
def scene_bg(x, y, w, h, sky=SKY):
    d.rectangle([x, y, x + w, y + h], fill=sky, outline=RULE)

def sc_kyiv(x, y, w, h):
    scene_bg(x, y, w, h, (206, 214, 230))
    px = x + w * 0.26
    d.line([px, y + 5, px, y + h - 7], fill=INK, width=3)
    d.rectangle([px, y + h * 0.36, px + w * 0.30, y + h * 0.50], fill=(58, 108, 198))
    d.rectangle([px, y + h * 0.50, px + w * 0.30, y + h * 0.64], fill=(242, 202, 42))
    for i in range(3):
        cx = x + w * (0.62 + i * 0.13)
        d.rectangle([cx - 4, y + h - 20, cx + 4, y + h - 7], fill=(255, 255, 255), outline=GREY)
        d.ellipse([cx - 3, y + h - 28, cx + 3, y + h - 19], fill=(246, 162, 42))
    d.line([x + w * 0.80, y + 8, x + w * 0.92, y + h * 0.42], fill=RED, width=2)
    d.ellipse([x + w * 0.90, y + h * 0.40, x + w * 0.96, y + h * 0.52], fill=(246, 140, 40))

def sc_tanker(x, y, w, h):
    scene_bg(x, y, w, h, (176, 205, 226))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(72, 128, 168))
    hx, hy = x + w * 0.10, y + h * 0.52
    d.polygon([(hx, hy), (hx + w * 0.62, hy), (hx + w * 0.55, hy + h * 0.16), (hx + w * 0.07, hy + h * 0.16)], fill=(44, 52, 64))
    d.rectangle([hx + w * 0.06, hy - h * 0.20, hx + w * 0.16, hy], fill=(220, 224, 228), outline=GREY)
    for i in range(3):
        d.rectangle([hx + w * (0.20 + i * 0.13), hy - h * 0.10, hx + w * (0.28 + i * 0.13), hy], fill=(150, 60, 40))
    mx, my = x + w * 0.82, y + h * 0.78
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(30, 30, 34))
    for a in range(8):
        import math
        d.line([mx, my, mx + 11 * math.cos(a * 0.785), my + 11 * math.sin(a * 0.785)], fill=(30, 30, 34), width=2)
    text(x + w * 0.82, y + 4, "?", F(SANS_B, 15), RED, "ma")

def sc_papua(x, y, w, h):
    scene_bg(x, y, w, h, (214, 230, 198))
    d.polygon([(x + w * 0.05, y + h), (x + w * 0.30, y + h * 0.30), (x + w * 0.55, y + h)], fill=(96, 140, 84))
    d.polygon([(x + w * 0.40, y + h), (x + w * 0.68, y + h * 0.42), (x + w * 0.95, y + h)], fill=(76, 120, 70))
    for i in range(4):
        hx = x + w * (0.18 + i * 0.17)
        hy = y + h - 16
        d.rectangle([hx - 6, hy - 8, hx + 6, hy], fill=(120, 84, 50))
        d.polygon([(hx - 8, hy - 8), (hx, hy - 15), (hx + 8, hy - 8)], fill=(70, 48, 28))
    d.ellipse([x + w * 0.80, y + 5, x + w * 0.80 + 18, y + 23], fill=(250, 180, 60))

def sc_chart(x, y, w, h):
    scene_bg(x, y, w, h, (240, 240, 236))
    bars = [("KOSPI", -5.01), ("NIKKEI", -2.70), ("NASDAQ", -2.37), ("S&P", -1.47),
            ("HSI", -1.17), ("ASX", 0.44), ("SENSEX", 0.52)]
    zero = y + h * 0.34
    d.line([x + 4, zero, x + w - 4, zero], fill=INK, width=1)
    bw = (w - 12) / len(bars)
    scale = (h * 0.58) / 5.2
    for i, (lab, v) in enumerate(bars):
        bx = x + 6 + i * bw
        bh = abs(v) * scale
        if v < 0:
            d.rectangle([bx, zero, bx + bw - 3, zero + bh], fill=RED)
        else:
            d.rectangle([bx, zero - bh, bx + bw - 3, zero], fill=GREEN)
        text(bx + (bw - 3) / 2, y + h - 9, lab, F(SANS, 5.5), GREY, "ma")

def sc_jobs(x, y, w, h):
    scene_bg(x, y, w, h, (232, 228, 216))
    bx, by = x + w * 0.28, y + h * 0.34
    d.rounded_rectangle([bx, by, bx + w * 0.44, by + h * 0.42], 4, fill=(96, 64, 40))
    d.rectangle([bx + w * 0.14, by - h * 0.12, bx + w * 0.30, by], outline=(96, 64, 40), width=3)
    d.line([bx, by + h * 0.20, bx + w * 0.44, by + h * 0.20], fill=(240, 210, 120), width=3)
    d.line([x + w * 0.16, y + h * 0.20, x + w * 0.34, y + h * 0.30], fill=RED, width=3)
    d.line([x + w * 0.34, y + h * 0.30, x + w * 0.50, y + h * 0.24], fill=RED, width=3)
    d.line([x + w * 0.50, y + h * 0.24, x + w * 0.72, y + h * 0.44], fill=RED, width=3)
    d.polygon([(x + w * 0.72, y + h * 0.44), (x + w * 0.64, y + h * 0.42), (x + w * 0.68, y + h * 0.34)], fill=RED)

def sc_bank(x, y, w, h):
    scene_bg(x, y, w, h, (250, 236, 204))
    d.polygon([(x + w * 0.14, y + h * 0.30), (x + w * 0.50, y + h * 0.10), (x + w * 0.86, y + h * 0.30)], fill=NAVY)
    for i in range(4):
        cx = x + w * (0.22 + i * 0.18)
        d.rectangle([cx - 4, y + h * 0.34, cx + 4, y + h * 0.78], fill=(255, 255, 255), outline=GREY)
    d.rectangle([x + w * 0.12, y + h * 0.78, x + w * 0.88, y + h * 0.88], fill=NAVY)
    d.ellipse([x + w * 0.44, y + h * 0.44, x + w * 0.56, y + h * 0.44 + w * 0.12], fill=GOLD)

def sc_train(x, y, w, h):
    scene_bg(x, y, w, h, (250, 226, 188))
    d.ellipse([x + w * 0.74, y + 5, x + w * 0.74 + 24, y + 29], fill=(250, 180, 60))
    by = y + h - 24
    d.rounded_rectangle([x + 8, by - 20, x + w - 24, by], 4, fill=(38, 88, 58))
    for i in range(4):
        d.rectangle([x + 14 + i * (w - 44) / 4, by - 15, x + 14 + i * (w - 44) / 4 + 12, by - 7], fill=(220, 236, 248))
    d.line([x + 4, by + 6, x + w - 4, by + 6], fill=INK, width=2)
    for i in range(6):
        d.line([x + 10 + i * (w - 20) / 5, by + 3, x + 10 + i * (w - 20) / 5, by + 9], fill=GREY, width=2)

def sc_factory(x, y, w, h):
    scene_bg(x, y, w, h, (216, 216, 222))
    d.rectangle([x + w * 0.12, y + h * 0.44, x + w * 0.62, y + h - 8], fill=(120, 124, 132))
    d.rectangle([x + w * 0.20, y + h * 0.18, x + w * 0.28, y + h * 0.44], fill=(96, 100, 108))
    d.rectangle([x + w * 0.34, y + h * 0.26, x + w * 0.41, y + h * 0.44], fill=(96, 100, 108))
    d.polygon([(x + w * 0.66, y + h - 8), (x + w * 0.76, y + h * 0.30), (x + w * 0.84, y + h * 0.52),
               (x + w * 0.92, y + h * 0.36), (x + w * 0.98, y + h - 8)], fill=(246, 140, 40))
    d.polygon([(x + w * 0.74, y + h - 8), (x + w * 0.82, y + h * 0.48), (x + w * 0.90, y + h - 8)], fill=(250, 200, 60))
    for i in range(3):
        d.rectangle([x + w * (0.18 + i * 0.14), y + h * 0.56, x + w * (0.26 + i * 0.14), y + h * 0.68], fill=(240, 230, 180))

def sc_lock(x, y, w, h):
    scene_bg(x, y, w, h, (226, 234, 244))
    cx, cy = x + w * 0.50, y + h * 0.58
    d.arc([cx - 16, cy - 34, cx + 16, cy - 2], 180, 360, fill=INK, width=5)
    d.rounded_rectangle([cx - 24, cy - 12, cx + 24, cy + 24], 5, fill=(196, 60, 44))
    d.ellipse([cx - 5, cy + 2, cx + 5, cy + 12], fill=(255, 255, 255))
    d.rectangle([cx - 2, cy + 8, cx + 2, cy + 16], fill=(255, 255, 255))
    d.line([cx + 12, cy - 30, cx + 26, cy - 18], fill=RED, width=3)
    for i in range(3):
        d.rectangle([x + w * 0.08, y + h * (0.18 + i * 0.16), x + w * 0.26, y + h * (0.24 + i * 0.16)], fill=(255, 255, 255), outline=GREY)

def sc_strike(x, y, w, h):
    scene_bg(x, y, w, h, (244, 232, 210))
    d.rectangle([x + w * 0.38, y + h * 0.16, x + w * 0.42, y + h - 8], fill=(120, 84, 50))
    d.rectangle([x + w * 0.16, y + h * 0.08, x + w * 0.64, y + h * 0.34], fill=(255, 255, 255), outline=RED, width=2)
    text(x + w * 0.40, y + h * 0.13, "SCIOPERO", F(SANS_B, 9), RED, "ma")
    text(x + w * 0.40, y + h * 0.24, "24H", F(SANS_B, 9), INK, "ma")
    d.line([x + w * 0.62, y + h - 10, x + w * 0.94, y + h - 10], fill=INK, width=2)
    d.rounded_rectangle([x + w * 0.66, y + h - 26, x + w * 0.92, y + h - 12], 3, fill=(70, 110, 160))
    d.line([x + w * 0.66, y + h - 26, x + w * 0.92, y + h - 12], fill=RED, width=2)

def sc_boarding(x, y, w, h):
    scene_bg(x, y, w, h, (176, 205, 226))
    d.rectangle([x, y + h * 0.64, x + w, y + h], fill=(72, 128, 168))
    d.polygon([(x + w * 0.06, y + h * 0.56), (x + w * 0.58, y + h * 0.56), (x + w * 0.52, y + h * 0.72), (x + w * 0.12, y + h * 0.72)], fill=(44, 52, 64))
    d.rectangle([x + w * 0.12, y + h * 0.40, x + w * 0.20, y + h * 0.56], fill=(220, 224, 228), outline=GREY)
    d.polygon([(x + w * 0.62, y + h * 0.66), (x + w * 0.86, y + h * 0.66), (x + w * 0.82, y + h * 0.76), (x + w * 0.66, y + h * 0.76)], fill=(240, 240, 240), outline=GREY)
    d.line([x + w * 0.60, y + h * 0.44, x + w * 0.74, y + h * 0.66], fill=INK, width=2)
    d.polygon([(x + w * 0.60, y + h * 0.44), (x + w * 0.66, y + h * 0.46), (x + w * 0.62, y + h * 0.52)], fill=RED)

def sc_gavel(x, y, w, h):
    scene_bg(x, y, w, h, (240, 230, 206))
    d.rectangle([x + w * 0.14, y + h - 16, x + w * 0.86, y + h - 8], fill=(96, 64, 40))
    d.ellipse([x + w * 0.36, y + h - 26, x + w * 0.64, y + h - 14], fill=(70, 46, 26))
    d.line([x + w * 0.34, y + h * 0.20, x + w * 0.56, y + h * 0.52], fill=(96, 64, 40), width=5)
    d.rectangle([x + w * 0.22, y + h * 0.08, x + w * 0.44, y + h * 0.26], fill=(120, 84, 50))
    d.line([x + w * 0.44, y + h * 0.10, x + w * 0.50, y + h * 0.20], fill=RED, width=2)
    d.line([x + w * 0.50, y + h * 0.20, x + w * 0.46, y + h * 0.28], fill=RED, width=2)

def sc_rocket(x, y, w, h):
    scene_bg(x, y, w, h, (30, 42, 78))
    cx = x + w * 0.50
    d.polygon([(cx - 9, y + h * 0.62), (cx, y + h * 0.10), (cx + 9, y + h * 0.62)], fill=(240, 242, 246))
    d.rectangle([cx - 9, y + h * 0.62, cx + 9, y + h * 0.74], fill=(200, 205, 214))
    d.polygon([(cx - 9, y + h * 0.62), (cx - 18, y + h * 0.78), (cx - 4, y + h * 0.74)], fill=(178, 40, 28))
    d.polygon([(cx + 9, y + h * 0.62), (cx + 18, y + h * 0.78), (cx + 4, y + h * 0.74)], fill=(178, 40, 28))
    d.polygon([(cx - 6, y + h * 0.76), (cx, y + h - 4), (cx + 6, y + h * 0.76)], fill=(250, 180, 60))
    d.ellipse([cx - 4, y + h * 0.30, cx + 4, y + h * 0.30 + 8], fill=(70, 130, 190))
    for (sx, sy) in [(0.16, 0.2), (0.84, 0.16), (0.24, 0.5), (0.78, 0.44), (0.66, 0.7)]:
        d.ellipse([x + w * sx - 1.5, y + h * sy - 1.5, x + w * sx + 1.5, y + h * sy + 1.5], fill=(255, 255, 255))

SCENES = {
    "kyiv": sc_kyiv, "tanker": sc_tanker, "papua": sc_papua, "chart": sc_chart,
    "jobs": sc_jobs, "bank": sc_bank, "train": sc_train, "factory": sc_factory,
    "lock": sc_lock, "strike": sc_strike, "boarding": sc_boarding,
    "gavel": sc_gavel, "rocket": sc_rocket,
}

# ---------------------------------------------------------------- layout
MX = 22
CW = W - 2 * MX

def header():
    y = 14
    text(MX, y, "THE WORLD IN ONE PAGE", F(SERIF_B, 17), NAVY)
    text(MX + CW, y + 2, "40 STORIES · 12 REGIONS · 13 FIELDS UP TOP", F(SANS_B, 9.5), GREY, "ra")
    y += 24
    text(MX, y, "Friday 4 December 2026", F(SERIF_B, 30), INK)
    text(MX + CW, y + 6, "FULL-DAY EDITION", F(SANS_B, 11), RED, "ra")
    y += 38
    text(MX, y, "US loses 6,000 jobs  ·  AI sell-off sweeps Asia  ·  Kyiv mourns, then missiles again",
         F(SANS_I, 12.5), RED)
    y += 20
    d.line([MX, y, MX + CW, y], fill=INK, width=2)
    return y + 6

def region_strip(y):
    counts = {}
    for m in MAIN:
        counts[m[9]] = counts.get(m[9], 0) + 1
    for a in ALSO:
        counts[a[1]] = counts.get(a[1], 0) + 1
    order = ["EUROPE", "E. EUROPE", "MIDDLE EAST", "AFRICA", "SOUTH ASIA", "SE ASIA",
             "EAST ASIA", "OCEANIA", "N. AMERICA", "LATIN AMERICA", "SPACE", "GLOBAL"]
    x = MX
    for r in order:
        label = f"{r} {counts.get(r, 0)}"
        f = F(SANS_B, 8)
        w = tw(label, f) + 10
        d.rounded_rectangle([x, y, x + w, y + 15], 3, fill=(236, 230, 216), outline=RULE)
        text(x + 5, y + 3, label, f, NAVY)
        x += w + 4
    return y + 21

def timeline(y):
    text(MX, y, "FRIDAY IN UTC", F(SANS_B, 8.5), GREY)
    x0, x1 = MX + 92, MX + CW
    d.line([x0, y + 6, x1, y + 6], fill=RULE, width=2)
    n = len(TIMELINE)
    for i, (t, lab) in enumerate(TIMELINE):
        cx = x0 + (x1 - x0) * (i + 0.5) / n
        d.ellipse([cx - 3, y + 3, cx + 3, y + 9], fill=RED)
        text(cx, y - 1, t, F(SANS_B, 8), INK, "ma")
        text(cx, y + 12, lab, F(SANS, 7.5), GREY, "ma")
    return y + 26

def card(x, y, w, h, item, num, large):
    place, field, tier, bb, bs, title, body, source, scene, region, mxy, why = item
    d.rounded_rectangle([x, y, x + w, y + h], 5, fill=CARD, outline=RULE)
    sh = 62 if large else 44
    sw = w - 64 if scene == "chart" else w - 10
    SCENES[scene](x + 5, y + 5, sw, sh)
    disc(x + w - 30, y + 5 + sh / 2, 21 if large else 18, bb, bs, TIER_FILL[tier])
    d.ellipse([x + 7, y + 7, x + 23, y + 23], fill=INK)
    text(x + 15, y + 9, str(num), F(SANS_B, 9), (255, 255, 255), "ma")
    ty = y + 5 + sh + 4
    chipw = tw(tier, F(SANS_B, 7.5)) + 10
    pf = fit(f"{place} · {field}", w - 14 - chipw - 4, 8 if large else 7.5)
    text(x + 7, ty, f"{place} · {field}", pf, NAVY)
    chip(x + w - 7 - chipw, ty - 1, tier, TIER_FILL[tier], 7.5)
    ty += 13
    tf = F(SERIF_B, 13.5 if large else 10.5)
    ty = para(x + 7, ty, title, tf, w - 14, 2, 15 if large else 12)
    bf = F(SANS, 9 if large else 7.9)
    ty = para(x + 7, ty + 1, body, bf, w - 14, 3 if large else 4, 11 if large else 9.6)
    if large:
        ty = para(x + 7, ty + 2, "WHY IT MATTERS: " + why, F(SANS_I, 8.2), w - 14, 2, 10, GREY)
    text(x + 7, y + h - 13, source, F(SANS, 7.5), GREY)

def numbers_box(x, y, w):
    text(x, y, "THE DAY IN NUMBERS", F(SANS_B, 10), NAVY)
    y += 15
    for big, lab in NUMBERS:
        d.rounded_rectangle([x, y, x + w, y + 30], 4, fill=NAVY)
        text(x + 8, y + 6, big, F(SANS_B, 14), (255, 255, 255))
        text(x + w - 8, y + 9, lab, F(SANS_B, 7.5), (200, 216, 238), "ra")
        y += 34
    return y

CONTINENTS = [
    [(0.06, 0.30), (0.16, 0.18), (0.28, 0.16), (0.30, 0.30), (0.26, 0.42), (0.20, 0.46), (0.12, 0.40)],
    [(0.24, 0.52), (0.32, 0.50), (0.36, 0.62), (0.32, 0.82), (0.28, 0.88), (0.26, 0.68)],
    [(0.46, 0.24), (0.54, 0.20), (0.56, 0.30), (0.50, 0.34), (0.47, 0.30)],
    [(0.47, 0.38), (0.56, 0.36), (0.59, 0.50), (0.55, 0.66), (0.50, 0.62), (0.47, 0.50)],
    [(0.57, 0.18), (0.78, 0.14), (0.88, 0.24), (0.84, 0.38), (0.72, 0.44), (0.63, 0.40), (0.58, 0.30)],
    [(0.64, 0.44), (0.72, 0.44), (0.70, 0.56), (0.65, 0.54)],
    [(0.78, 0.48), (0.86, 0.50), (0.84, 0.60), (0.79, 0.58)],
    [(0.82, 0.68), (0.93, 0.66), (0.95, 0.78), (0.86, 0.84), (0.82, 0.76)],
]
ALSO_DOTS = {
    "EUROPE": (0.49, 0.27), "E. EUROPE": (0.56, 0.28), "MIDDLE EAST": (0.60, 0.40),
    "AFRICA": (0.47, 0.50), "SOUTH ASIA": (0.68, 0.50), "SE ASIA": (0.78, 0.54),
    "EAST ASIA": (0.82, 0.32), "OCEANIA": (0.90, 0.76), "N. AMERICA": (0.18, 0.36),
    "LATIN AMERICA": (0.30, 0.66), "SPACE": (0.24, 0.46), "GLOBAL": (0.50, 0.90),
}

def map_box(x, y, w, h):
    text(x, y, "WHERE IT HAPPENED", F(SANS_B, 10), NAVY)
    y += 15
    d.rounded_rectangle([x, y, x + w, y + h], 5, fill=(228, 238, 246), outline=RULE)
    for poly in CONTINENTS:
        d.polygon([(x + px * w, y + py * h) for px, py in poly], fill=(196, 214, 178), outline=(150, 168, 138))
    for i, m in enumerate(MAIN):
        px, py = x + m[10][0] * w, y + m[10][1] * h
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
        text(px, py - 5, str(i + 1), F(SANS_B, 8), (255, 255, 255), "ma")
    for r, (px0, py0) in ALSO_DOTS.items():
        px, py = x + px0 * w, y + py0 * h
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=GOLD, outline=(255, 255, 255), width=1)
    text(x + 6, y + h - 13, "numbered: pictured above · dot: also on Friday", F(SANS, 7), GREY)
    return y + h + 4

def also_band(y):
    text(MX, y, "ALSO ON FRIDAY — 14 TO 40", F(SANS_B, 10), NAVY)
    text(MX + CW, y + 1, "every line dated Fri 4 Dec 2026", F(SANS_I, 8), GREY, "ra")
    y += 15
    colw = (CW - 16) / 3
    rows = 9
    for i, (s, region, field) in enumerate(ALSO):
        col, row = i // rows, i % rows
        x = MX + col * (colw + 8)
        yy = y + row * 20
        d.ellipse([x, yy + 1, x + 15, yy + 16], fill=(236, 230, 216), outline=RULE)
        text(x + 7.5, yy + 3, str(14 + i), F(SANS_B, 7.5), NAVY, "ma")
        para(x + 19, yy, s, F(SANS, 8), colw - 21, 2, 9.5)
    return y + rows * 20 + 4

def date_check(y):
    d.rounded_rectangle([MX, y, MX + CW, y + 84], 5, fill=(252, 244, 238), outline=RED, width=2)
    text(MX + 8, y + 5, "DATE CHECK", F(SANS_B, 10.5), RED)
    text(MX + 92, y + 6, "Every story here happened, or was first reported, on Friday 4 December 2026.", F(SANS, 8.5), INK)
    colw = (CW - 24) / 3
    text(MX + 8, y + 22, "KEPT OUT — EARLIER", F(SANS_B, 7.5), RED)
    para(MX + 8, y + 33, DATE_EARLIER, F(SANS, 7.3), colw, 5, 9)
    text(MX + 12 + colw, y + 22, "KEPT OUT — STILL TO COME", F(SANS_B, 7.5), RED)
    para(MX + 12 + colw, y + 33, DATE_FUTURE, F(SANS, 7.3), colw, 5, 9)
    text(MX + 16 + 2 * colw, y + 22, "DAY CERTAIN, HOUR NOT PINNED", F(SANS_B, 7.5), RED)
    para(MX + 16 + 2 * colw, y + 33, DATE_HOUR, F(SANS, 7.3), colw, 5, 9)
    return y + 88

def footer(y):
    text(MX, y, "HOW SURE:", F(SANS_B, 8.5), NAVY)
    x = MX + 62
    for tier, gloss in [("OFFICIAL", "authority's own word"), ("CONFIRMED", "2+ independent"),
                        ("REPORTED", "named outlets"), ("CLAIM", "one side, unverified")]:
        x += chip(x, y - 1, tier, TIER_FILL[tier], 7.5) + 4
        text(x, y + 1, gloss, F(SANS, 7.5), GREY)
        x += tw(gloss, F(SANS, 7.5)) + 10
    y += 16
    para(MX, y, WHY_LINE, F(SANS_I, 9), CW, 2, 11, INK)
    y += 24
    text(MX, y, "Sources named on every card. One CLAIM-tier story counted (card 2), labelled and unverified. Scenes are drawn illustrations, not photographs.",
         F(SANS, 7.5), GREY)
    return y + 12

def main():
    y = header()
    y = region_strip(y)
    y = timeline(y)
    rail_w = 252
    grid_w = CW - rail_w - 10
    gy = y
    w3 = (grid_w - 12) / 3
    for i in range(3):
        card(MX + i * (w3 + 6), gy, w3, 196, MAIN[i], i + 1, True)
    gy += 202
    w5 = (grid_w - 24) / 5
    for i in range(5):
        card(MX + i * (w5 + 6), gy, w5, 158, MAIN[3 + i], 4 + i, False)
    gy += 164
    for i in range(5):
        card(MX + i * (w5 + 6), gy, w5, 158, MAIN[8 + i], 9 + i, False)
    gy += 164
    rx = MX + grid_w + 10
    ry = numbers_box(rx, y, rail_w)
    map_box(rx, ry + 2, rail_w, gy - ry - 21)
    y = also_band(gy)
    y = date_check(y)
    footer(y)
    img.save("entry.png", optimize=True)

if __name__ == "__main__":
    main()
