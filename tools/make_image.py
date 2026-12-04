#!/usr/bin/env python3
"""Friday 4 December 2026 world-news frontpage, 1024x1024.

v2 of the make.fun news-image-20261204 entry. Deterministic Pillow drawing:
no randomness, no network, fixed story data verified for Fri 4 Dec 2026.
Run from the entry folder:  python3 tools/make_image.py
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 14
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 243, 234)
INK = (26, 26, 30)
NAVY = (18, 38, 74)
RED = (178, 34, 34)
GREEN = (28, 110, 60)
GOLD = (150, 108, 20)
PURPLE = (118, 78, 158)
GREY = (105, 100, 92)
SKY = (196, 220, 238)
SEA = (120, 170, 205)
SAND = (238, 226, 196)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

TIER_BG = {
    "OFFICIAL": GREEN,
    "CONFIRMED": NAVY,
    "REPORTED": GOLD,
    "CLAIM": RED,
    "DUE": PURPLE,
}

canvas = Image.new("RGB", (W, H), PAPER)
pen = ImageDraw.Draw(canvas)


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


def measure(s, f):
    return pen.textlength(s, font=f)


def put(x, y, s, f, fill=INK, anchor="la"):
    pen.text((x, y), s, font=f, fill=fill, anchor=anchor)


def fitted(s, max_w, start):
    size = start
    while size > 5 and measure(s, font(SANS_B, size)) > max_w:
        size -= 0.5
    return font(SANS_B, size)


def wrap_lines(s, f, max_w, max_lines):
    words = s.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if measure(trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
            if len(lines) == max_lines:
                break
    if len(lines) < max_lines and cur:
        lines.append(cur)
    return lines[:max_lines]


def para(x, y, s, f, max_w, max_lines, line_h, fill=INK):
    lines = wrap_lines(s, f, max_w, max_lines)
    for i, ln in enumerate(lines):
        put(x, y + i * line_h, ln, f, fill)
    return y + len(lines) * line_h


def tier_chip(x, y, tier, size=8):
    f = font(SANS_B, size)
    w = measure(tier, f) + 10
    pen.rounded_rectangle([x, y, x + w, y + size + 6], 3, fill=TIER_BG[tier])
    put(x + 5, y + 3, tier, f, (255, 255, 255))
    return w


def number_disc(cx, cy, r, big, small):
    pen.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    f1 = fitted(big, 2 * r - 5, 15)
    f2 = fitted(small, 2 * r - 4, 7.5)
    put(cx, cy - 9, big, f1, (255, 255, 255), "ma")
    put(cx, cy + 5, small, f2, (255, 255, 255), "ma")


REGIONS = ["EUROPE", "MIDDLE EAST", "AFRICA", "SOUTH ASIA", "SE ASIA", "EAST ASIA",
           "OCEANIA", "N. AMERICA", "LATIN AMERICA", "SPACE", "GLOBAL"]

TIMELINE = [
    ("04:30", "RBI +50bp"),
    ("09:00", "Paris talks"),
    ("09:30", "F1 FP1"),
    ("12:55", "Falcon 9"),
    ("13:30", "US jobs"),
    ("20:02", "NROL-132"),
]

# place, field, tier, badge big, badge small, title, body, source, scene
MAIN = [
    ("KYIV", "WAR", "OFFICIAL", "13", "DEAD",
     "Kyiv mourns: flags half-mast on Friday",
     "City marks a day of mourning for 13 civilians killed Dec 2-3; entertainment banned across the capital.",
     "Kyiv city admin", "flags"),
    ("PYONGYANG", "DIPLOMACY", "OFFICIAL", "DAWN", "HOME",
     "Kim Jong Un home at dawn after China visit",
     "KCNA: private train reached Pyongyang early Fri; ties with Beijing moved to a 'new higher stage'.",
     "KCNA via Reuters", "train"),
    ("TOKYO-SEOUL", "MARKETS", "CONFIRMED", "-0.8%", "KOSPI",
     "Asia whipsaws as AI doubts resurface",
     "Early gains reversed: Nikkei -0.6% off a one-month top, Kospi -0.8% after +2.7%; caution before US jobs.",
     "Reuters, WSJ", "chart"),
    ("MUMBAI", "CENTRAL BANK", "CONFIRMED", "6.00%", "+50BP",
     "RBI hikes repo rate 50bp to 6.00%",
     "Surprise front-load vs +25bp consensus; Axis Bank: further hikes on cards.",
     "RBI; Reuters, Forbes India", "bank"),
    ("WASHINGTON", "JOBS", "DUE", "+86K", "EXP.",
     "US November jobs report due 13:30 UTC",
     "Consensus +86k to +92k; jobless 4.1%. Last print before Fed Dec 9.",
     "BLS schedule", "jobs"),
    ("CAPE CANAVERAL", "SPACE", "DUE", "12:55", "UTC",
     "Falcon 9 due to lift MDA CHORUS satellites",
     "SLC-40: 2 MDA radar sats + ICEYE + ROSE. Booster's 15th flight.",
     "SpaceX schedule", "rocket"),
    ("MANILA", "WEATHER", "OFFICIAL", "100", "MM",
     "Philippines braces for 50-100mm of rain",
     "LPA off Zamboanga del Norte; flood warnings in 20+ areas.",
     "PAGASA 5am advisory", "rain"),
    ("ABU DHABI", "MOTORSPORT", "DUE", "282", "PTS",
     "F1 finale opens: fight for third place",
     "FP1 09:30, FP2 13:00 UTC. Russell 282 leads Hamilton by 7.",
     "Formula1.com", "f1"),
    ("GENEVA", "CHESS", "DUE", "5-3", "LEADS",
     "World title Game 9 due 14:00 UTC",
     "Sindarov leads Gukesh 5-3, has White Fri. First to 7.5 wins.",
     "FIDE, ChessBase", "chess"),
    ("BANJUL", "ELECTION", "OFFICIAL", "1.15M", "VOTERS",
     "Gambia cooling-off day before Saturday vote",
     "Campaign ended Thu. 7 candidates, no runoff; Barrow seeks term 3.",
     "IEC, AP", "ballot"),
    ("ROME", "LABOUR", "OFFICIAL", "24H", "STRIKE",
     "Italy general strike stops trains, flights",
     "24h walkout Fri: rail to 21:00, flights protected 07-10 & 18-21 only.",
     "MIT calendar, ENAC", "strike"),
    ("THE HAGUE", "JUSTICE", "DUE", "2ND", "WITNESS",
     "Duterte trial: second witness due Friday",
     "Court resumes 10:00 CET; Ressa done Thu. ~100 witnesses planned.",
     "ICC, Rappler", "scales"),
    ("PARIS", "SANCTIONS", "CONFIRMED", "40", "NATIONS",
     "40 nations meet on Russia's shadow fleet",
     "France + Britain host ministers from 09:00 GMT on tanker boardings.",
     "AFP, Reuters", "tanker"),
]

ALSO = [
    "Modi begins Tirupati visit Fri (PIB)",
    "London publishes UK-EU reset texts (Euronews)",
    "Mercosur leaders meet; Milei takes chair (EFE)",
    "Eisenkot's Yashar split on unity path (JPost)",
    "Newsom death-row reply due Fri (AP)",
    "Oyo lawyer's wife arrested (Punch)",
    "S. Sudan voter registration closes Sat (NEC)",
    "Flipkart handover: Kalyan's last day (Press)",
    "Hang Seng TECH 30 to 50 at Fri close (HSI Co)",
    "ASX +0.8%, 7th gain, near record (AAP)",
    "Sensex flat open before RBI call (Bus. Line)",
    "Bank Indonesia defends rupiah (Reuters)",
    "PBOC sets yuan fix at 6.7050 (FXStreet)",
    "China cyber stocks surge Fri (Reuters)",
    "Bitcoin -3.5% to $51,835 (Reuters)",
    "Woolworths misled shoppers: court (FNN)",
    "Premier Investments AGM Fri (Motley Fool)",
    "Tamil Nadu heavy rain, north fog (IMD)",
    "Navy Day OpDemo off RK Beach (ENC, IANS)",
    "NROL-132 Falcon 9 due 20:02 UTC (SpaceX)",
    "NBA Cup QF: Hawks v 76ers (NBA sched.)",
    "NBA Cup QF: Mavericks v Spurs (NBA sched.)",
    "Bundesliga: Bayern v Paderborn (Bundesliga)",
    "Ligue 1: Toulouse v PSG (Ligue 1)",
    "Austria: Altach v Salzburg (Bundesliga AT)",
    "F2 qualifying: Dunne 219, Tsolov 213 (FIA F2)",
    "Jennifer Lopez Yasalam concert (Etihad Live)",
    "Guwahati QF: Tanvi v Bansod (BWF)",
    "Guwahati men's QFs Fri (BWF)",
    "HK squash men's QFs Fri (PSA)",
    "HK squash women's QFs Fri (PSA)",
    "Golf: Niemann leads Aus. Open R2 (AP)",
    "Snooker QFs: Trump v O'Sullivan (TNT)",
]

NUMBERS = [
    ("13", "KYIV DEAD MOURNED"),
    ("$51,835", "BITCOIN -3.5%"),
    ("6.00%", "RBI REPO +50BP"),
    ("+86k", "US JOBS CONSENSUS"),
    ("100mm", "PHILIPPINES RAIN"),
    ("5-3", "CHESS SCORE"),
    ("1.15m", "GAMBIA VOTERS"),
    ("24h", "ITALY STRIKE"),
    ("40", "PARIS NATIONS"),
]

WHY = ("Mumbai's surprise 50bp hike sets the risk tone before Washington's jobs print; Italy's general "
       "strike and Paris's shadow-fleet talks show Europe squeezed at home and at sea, while Kyiv mourns.")

DATE_EARLIER = ("Kyiv strikes Dec 2-3 (mourning Fri counted) · Hormuz mine claims Dec 1-3 (IRGC, unverified; "
                "UKMTO LNG strike Dec 2) · Rajya Sabha bills Dec 3 · Corum quake Dec 3 · Chess G8 Dec 3 · "
                "EU Meta Dec 3 · UBS Dec 3 · Nepal toll Dec 3 · WMO Dec 3 · Trump-Warsh call Dec 3 · "
                "Kharkiv bus Dec 2 · Sudan drones Dec 1-2")
DATE_FUTURE = ("Gambia vote Sat · F1 qualifying Sat, race Sun · WBBL final Sat · Hasan execution Sat · "
               "Fed decision Wed Dec 9 · Eisenkot deadline Dec 6 · F2 sprint Sat, feature Sun · snooker semis Sat")
DATE_HOUR = ("Day certain, hour not pinned: Woolworths ruling · Premier AGM · UK-EU legal texts · Oyo arrest reports")

# lon, lat for the 13 main stories, in card order
PINS = [
    (30.5, 50.4), (125.8, 39.0), (139.7, 35.7), (72.9, 19.1), (-77.0, 38.9),
    (-80.6, 28.5), (121.0, 14.6), (54.4, 24.5), (6.1, 46.2), (-16.6, 13.5),
    (12.5, 41.9), (4.3, 52.1), (2.35, 48.9),
]


# ---------- scenes (drawn, vector style) ----------

def scene_box(x, y, w, h, sky=SKY):
    pen.rectangle([x, y, x + w, y + h], fill=sky)


def sc_flags(x, y, w, h):
    scene_box(x, y, w, h)
    gy = y + h - 10
    pen.rectangle([x, gy, x + w, y + h], fill=(120, 120, 120))
    for i, fx in enumerate((0.18, 0.42, 0.66)):
        px = x + w * fx
        pen.line([px, y + 8, px, gy], fill=(60, 60, 60), width=2)
        fy = y + 16 + (i % 2) * 4
        pen.rectangle([px, fy, px + 26, fy + 8], fill=(60, 110, 200))
        pen.rectangle([px, fy + 8, px + 26, fy + 16], fill=(245, 200, 40))
    pen.ellipse([x + w * 0.82, y + 8, x + w * 0.82 + 16, y + 24], fill=(245, 200, 40))


def sc_train(x, y, w, h):
    scene_box(x, y, w, h)
    pen.ellipse([x + w - 46, y + 6, x + w - 26, y + 26], fill=(245, 180, 60))
    ty = y + h - 30
    pen.rectangle([x + 8, ty, x + w - 30, ty + 18], fill=(30, 90, 60))
    pen.polygon([(x + w - 30, ty), (x + w - 8, ty + 9), (x + w - 30, ty + 18)], fill=(30, 90, 60))
    for i in range(6):
        pen.rectangle([x + 16 + i * 26, ty + 4, x + 32 + i * 26, ty + 11], fill=(220, 235, 245))
    pen.line([x, ty + 22, x + w, ty + 22], fill=(70, 70, 70), width=2)
    for i in range(9):
        pen.line([x + 10 + i * 30, ty + 20, x + 16 + i * 30, ty + 24], fill=(70, 70, 70), width=1)


def sc_chart(x, y, w, h):
    scene_box(x, y, w, h, (250, 250, 248))
    data = [("NKY", -0.6), ("KOS", -0.8), ("MSCI", -0.5), ("SHG", 0.1), ("HSI", -0.1), ("ASX", 0.8)]
    base = y + h - 16
    pen.line([x + 6, base, x + w - 6, base], fill=(90, 90, 90), width=1)
    bw = (w - 24) / len(data)
    pts = []
    for i, (lab, v) in enumerate(data):
        bx = x + 12 + i * bw
        bh = abs(v) * (h - 34)
        col = GREEN if v >= 0 else RED
        if v >= 0:
            pen.rectangle([bx, base - bh, bx + bw - 6, base], fill=col)
        else:
            pen.rectangle([bx, base, bx + bw - 6, base + bh * 0.4], fill=col)
        put(bx + (bw - 6) / 2, base + 3, lab, font(SANS_B, 7), INK, "ma")
        pts.append((bx + (bw - 6) / 2, base - bh - 6 if v >= 0 else base - 8))
    pen.line(pts, fill=NAVY, width=2)


def sc_bank(x, y, w, h):
    scene_box(x, y, w, h)
    pen.polygon([(x + w * 0.2, y + 12), (x + w * 0.8, y + 12), (x + w * 0.5, y + 4)], fill=NAVY)
    put(x + w * 0.5, y + 6, "%", font(SANS_B, 9), (255, 255, 255), "ma")
    for i in range(4):
        cx = x + w * (0.28 + i * 0.15)
        pen.rectangle([cx, y + 14, cx + 7, y + h - 8], fill=(240, 240, 238))
    pen.rectangle([x + w * 0.18, y + h - 8, x + w * 0.82, y + h - 4], fill=NAVY)


def sc_jobs(x, y, w, h):
    scene_box(x, y, w, h, SAND)
    bx, by = x + w * 0.3, y + h * 0.34
    pen.rounded_rectangle([bx, by, bx + w * 0.4, by + h * 0.42], 3, fill=(120, 80, 40))
    pen.rectangle([bx, by + h * 0.18, bx + w * 0.4, by + h * 0.24], fill=(90, 60, 30))
    pen.rectangle([bx + w * 0.16, by - 6, bx + w * 0.24, by], fill=(90, 60, 30))
    put(x + w * 0.5, by + h * 0.26, "JOBS", font(SANS_B, 8), (255, 240, 210), "ma")


def sc_rocket(x, y, w, h):
    scene_box(x, y, w, h, (30, 40, 80))
    for i, (sx, sy) in enumerate(((0.15, 0.2), (0.3, 0.5), (0.7, 0.25), (0.85, 0.45), (0.55, 0.15))):
        pen.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3], fill=(255, 255, 255))
    rx = x + w * 0.46
    pen.polygon([(rx, y + 4), (rx + 8, y + 16), (rx - 8, y + 16)], fill=(240, 240, 240))
    pen.rectangle([rx - 8, y + 16, rx + 8, y + h - 12], fill=(240, 240, 240))
    pen.polygon([(rx - 8, y + h - 12), (rx, y + h - 4), (rx + 8, y + h - 12)], fill=(245, 160, 40))
    pen.ellipse([rx - 3, y + 20, rx + 3, y + 26], fill=NAVY)


def sc_rain(x, y, w, h):
    scene_box(x, y, w, h, (170, 190, 205))
    pen.ellipse([x + w * 0.2, y + 4, x + w * 0.55, y + 20], fill=(110, 120, 130))
    pen.ellipse([x + w * 0.45, y + 6, x + w * 0.8, y + 22], fill=(100, 110, 122))
    for i in range(10):
        rx = x + 12 + i * (w - 24) / 10
        pen.line([rx, y + 24, rx - 3, y + 32], fill=(60, 110, 180), width=2)
    pen.rectangle([x, y + h - 8, x + w, y + h], fill=(90, 140, 190))


def sc_f1(x, y, w, h):
    scene_box(x, y, w, h, SAND)
    pen.rectangle([x, y + h - 10, x + w, y + h], fill=(60, 60, 60))
    cy = y + h - 20
    pen.polygon([(x + 14, cy), (x + w * 0.45, cy - 6), (x + w * 0.72, cy - 2), (x + w - 12, cy)], fill=RED)
    pen.rectangle([x + w * 0.42, cy - 12, x + w * 0.55, cy - 6], fill=INK)
    pen.rectangle([x + 10, cy - 10, x + 16, cy], fill=INK)
    for wx in (0.22, 0.78):
        pen.ellipse([x + w * wx, cy - 2, x + w * wx + 12, cy + 10], fill=(20, 20, 20))


def sc_chess(x, y, w, h):
    scene_box(x, y, w, h, (250, 248, 240))
    bx, by = x + w * 0.3, y + 6
    sq = 9
    for r in range(3):
        for c in range(6):
            col = (200, 170, 130) if (r + c) % 2 else (240, 230, 210)
            pen.rectangle([bx + c * sq, by + r * sq, bx + (c + 1) * sq, by + (r + 1) * sq], fill=col)
    kx = x + w * 0.18
    pen.polygon([(kx, y + h - 6), (kx + 4, y + 10), (kx + 12, y + 6), (kx + 16, y + 14),
                 (kx + 12, y + 18), (kx + 14, y + h - 6)], fill=INK)
    put(x + w * 0.72, y + h * 0.4, "5-3", font(SANS_B, 13), RED, "ma")


def sc_ballot(x, y, w, h):
    scene_box(x, y, w, h, SAND)
    bx, by = x + w * 0.34, y + h * 0.4
    pen.rectangle([bx, by, bx + w * 0.32, by + h * 0.45], fill=(240, 240, 238), outline=NAVY)
    pen.rectangle([bx + 6, by + 5, bx + w * 0.32 - 6, by + 8], fill=NAVY)
    pen.rectangle([bx + w * 0.1, by - 12, bx + w * 0.22, by + 4], fill=(255, 255, 255), outline=GREY)
    put(bx + w * 0.16, by - 11, "X", font(SANS_B, 8), RED, "ma")


def sc_strike(x, y, w, h):
    scene_box(x, y, w, h)
    ty = y + h - 24
    pen.rectangle([x + 6, ty, x + w * 0.62, ty + 14], fill=(200, 60, 50))
    for i in range(4):
        pen.rectangle([x + 12 + i * 20, ty + 3, x + 26 + i * 20, ty + 9], fill=(230, 240, 248))
    pen.line([x, ty + 17, x + w, ty + 17], fill=(70, 70, 70), width=2)
    sx = x + w * 0.72
    pen.line([sx, y + h - 4, sx, y + 8], fill=(80, 60, 40), width=2)
    pen.rectangle([sx - 16, y + 4, sx + 16, y + 18], fill=(255, 255, 255), outline=RED)
    put(sx, y + 6, "24H", font(SANS_B, 8), RED, "ma")


def sc_scales(x, y, w, h):
    scene_box(x, y, w, h, SAND)
    cx = x + w * 0.5
    pen.line([cx, y + 6, cx, y + h - 8], fill=NAVY, width=2)
    pen.line([cx - w * 0.3, y + 10, cx + w * 0.3, y + 10], fill=NAVY, width=2)
    for sgn in (-1, 1):
        px = cx + sgn * w * 0.3
        pen.line([px, y + 10, px - 9, y + 22], fill=NAVY, width=1)
        pen.line([px, y + 10, px + 9, y + 22], fill=NAVY, width=1)
        pen.arc([px - 11, y + 18, px + 11, y + 30], 0, 180, fill=GOLD, width=2)
    pen.rectangle([cx - 12, y + h - 8, cx + 12, y + h - 4], fill=NAVY)


def sc_tanker(x, y, w, h):
    scene_box(x, y, w, h, SKY)
    pen.rectangle([x, y + h - 12, x + w, y + h], fill=SEA)
    hy = y + h - 22
    pen.polygon([(x + 10, hy), (x + w - 16, hy), (x + w - 26, hy + 10), (x + 18, hy + 10)], fill=(40, 40, 46))
    pen.rectangle([x + w * 0.3, hy - 8, x + w * 0.62, hy], fill=(200, 90, 40))
    pen.rectangle([x + w * 0.78, hy - 12, x + w * 0.86, hy], fill=(240, 240, 240))


SCENES = {
    "flags": sc_flags, "train": sc_train, "chart": sc_chart, "bank": sc_bank,
    "jobs": sc_jobs, "rocket": sc_rocket, "rain": sc_rain, "f1": sc_f1,
    "chess": sc_chess, "ballot": sc_ballot, "strike": sc_strike,
    "scales": sc_scales, "tanker": sc_tanker,
}


# ---------- layout ----------

def masthead():
    put(MARGIN, 14, "THE WORLD IN ONE PAGE", font(SANS_B, 13), RED)
    put(W - MARGIN, 14, "46 STORIES - 11 REGIONS - 13 FIELDS", font(SANS_B, 11), NAVY, "ra")
    put(W // 2, 34, "FRIDAY 4 DECEMBER 2026", font(SERIF_B, 40), INK, "ma")
    put(W // 2, 80, "KYIV MOURNS - KIM HOME AT DAWN - ASIA WHIPSAWS", font(SANS_B, 15), RED, "ma")
    put(W // 2, 100, "RBI hikes 50bp to 6%, Italy on strike, US jobs due, F1 finale opens, Gambia votes tomorrow",
        font(SANS, 11.5), GREY, "ma")
    pen.line([MARGIN, 118, W - MARGIN, 118], fill=INK, width=2)


def region_chips(y):
    x = MARGIN
    f = font(SANS_B, 8.5)
    for name in REGIONS:
        w = measure(name, f) + 14
        pen.rounded_rectangle([x, y, x + w, y + 15], 7, outline=NAVY)
        put(x + w / 2, y + 3, name, f, NAVY, "ma")
        x += w + 5


def timeline(y):
    put(MARGIN, y, "FRIDAY IN UTC", font(SANS_B, 9), RED)
    x0, x1 = MARGIN + 110, W - MARGIN - 10
    pen.line([x0, y + 8, x1, y + 8], fill=INK, width=1)
    slots = [0.05, 0.23, 0.41, 0.59, 0.77, 0.95]
    for (lab, what), fr in zip(TIMELINE, slots):
        px = x0 + (x1 - x0) * fr
        pen.ellipse([px - 4, y + 4, px + 4, y + 12], fill=RED)
        put(px, y + 15, lab, font(SANS_B, 10), INK, "ma")
        put(px, y + 27, what, font(SANS, 8.5), GREY, "ma")


def card(x, y, w, h, item, num, large):
    place, field, tier, bb, bs, title, body, source, scene = item
    pen.rounded_rectangle([x, y, x + w, y + h], 5, fill=(255, 255, 255), outline=(190, 182, 165))
    hh = 17 if large else 15
    pen.rounded_rectangle([x, y, x + w, y + hh], 5, fill=NAVY)
    pen.rectangle([x, y + hh - 5, x + w, y + hh], fill=NAVY)
    tf = font(SANS_B, 7.5)
    head = f"{num} {place} - {field}"
    hf = fitted(head, w - measure(tier, tf) - 24, 9 if large else 7.5)
    put(x + 6, y + 3, head, hf, (255, 255, 255))
    twd = measure(tier, tf) + 8
    pen.rounded_rectangle([x + w - twd - 4, y + 3, x + w - 4, y + hh - 3], 3, fill=TIER_BG[tier])
    put(x + w - twd, y + 4, tier, tf, (255, 255, 255))
    sh = 74 if large else 38
    SCENES[scene](x + 5, y + hh + 4, w - 10, sh)
    number_disc(x + w - 26, y + hh + sh - (20 if large else 16), 19 if large else 15, bb, bs)
    ty = y + hh + sh + (8 if large else 6)
    tf2 = font(SANS_B, 14.5 if large else 12)
    tlh = 17 if large else 13
    tlines = wrap_lines(title, tf2, w - 12, 2)
    for i, ln in enumerate(tlines):
        put(x + 6, ty + i * tlh, ln, tf2, INK)
    by = ty + len(tlines) * tlh + 2
    bf = font(SANS, 10.5 if large else 9.5)
    blh = 12.5 if large else 10.5
    blines = wrap_lines(body, bf, w - 12, 2)
    for i, ln in enumerate(blines):
        put(x + 6, by + i * blh, ln, bf, (50, 50, 50))
    put(x + 6, by + len(blines) * blh + 2, "Source: " + source, font(SANS, 8), GREY)


def grid(y):
    gap = 6
    w3 = (CONTENT_W - 2 * gap) / 3
    for i in range(3):
        card(MARGIN + i * (w3 + gap), y, w3, 186, MAIN[i], i + 1, True)
    w5 = (CONTENT_W - 4 * gap) / 5
    for i in range(5):
        card(MARGIN + i * (w5 + gap), y + 192, w5, 124, MAIN[3 + i], 4 + i, False)
    for i in range(5):
        card(MARGIN + i * (w5 + gap), y + 322, w5, 124, MAIN[8 + i], 9 + i, False)
    return y + 446


def why_band(y):
    pen.rounded_rectangle([MARGIN, y, W - MARGIN, y + 30], 4, fill=(252, 246, 224), outline=GOLD)
    put(MARGIN + 8, y + 3, "WHY IT MATTERS", font(SANS_B, 9), RED)
    para(MARGIN + 8, y + 14, WHY, font(SANS, 9.5), CONTENT_W - 16, 2, 11, INK)


LAND = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66), (-80, 62), (-78, 58),
     (-65, 50), (-55, 47), (-65, 44), (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-81, 26),
     (-84, 30), (-89, 29), (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-87, 16), (-83, 9),
     (-79, 9), (-77, 7), (-80, 10), (-86, 13), (-92, 15), (-97, 16), (-102, 18), (-105, 20),
     (-108, 23), (-110, 24), (-114, 29), (-117, 33), (-122, 37), (-124, 42), (-124, 47),
     (-130, 55), (-140, 60), (-152, 58), (-162, 61)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -13), (-40, -21),
     (-48, -26), (-52, -33), (-58, -39), (-65, -41), (-67, -46), (-69, -52), (-71, -54),
     (-74, -50), (-73, -44), (-72, -38), (-70, -30), (-70, -22), (-75, -15), (-77, -12),
     (-80, -5), (-80, 1)],
    [(-17, 15), (-16, 21), (-10, 29), (-6, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (38, 22), (40, 15), (43, 12), (51, 12), (51, 10), (48, 5), (41, -2), (40, -10),
     (36, -18), (33, -26), (28, -33), (20, -35), (17, -32), (13, -27), (12, -18), (13, -12),
     (9, -1), (9, 4), (-8, 5), (-13, 8)],
    [(-9, 43), (-2, 44), (0, 46), (-2, 49), (2, 51), (5, 53), (8, 55), (8, 57), (12, 56),
     (18, 56), (21, 55), (24, 58), (28, 59), (30, 60), (28, 66), (32, 70), (45, 68), (60, 69),
     (75, 72), (90, 75), (105, 77), (120, 73), (140, 72), (155, 70), (170, 66), (178, 65),
     (170, 60), (160, 55), (156, 51), (142, 50), (140, 40), (135, 35), (129, 33), (122, 31),
     (120, 25), (110, 20), (108, 15), (105, 9), (103, 2), (100, 6), (98, 10), (94, 17),
     (92, 22), (88, 22), (80, 13), (77, 8), (73, 18), (72, 20), (66, 25), (61, 25), (57, 27),
     (50, 29), (48, 30), (44, 29), (42, 24), (39, 21), (35, 28), (34, 31), (36, 36), (30, 36),
     (27, 37), (23, 36), (19, 40), (15, 38), (12, 44), (8, 44), (3, 43), (-2, 37), (-6, 36),
     (-9, 37), (-9, 43)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32), (132, -32),
     (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -26),
     (150, -22), (146, -19), (142, -11), (142, -14), (141, -17), (136, -15), (136, -12),
     (132, -11), (130, -12), (126, -14), (122, -17), (118, -20), (114, -22)],
    [(-5, 50), (-3, 53), (-5, 55), (-3, 58), (-1, 57), (1, 52), (0, 51)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (141, 43), (143, 44), (142, 45),
     (140, 42), (139, 38), (135, 34), (131, 32)],
]


def world_map(x, y, w, h):
    pen.rounded_rectangle([x, y, x + w, y + h], 4, fill=(225, 238, 248), outline=(170, 190, 205))
    put(x + 8, y + 5, "WHERE THE 13 MAIN STORIES SIT", font(SANS_B, 9), NAVY)

    def proj(lon, lat):
        return x + 10 + (lon + 180) / 360 * (w - 20), y + 24 + (75 - lat) / 130 * (h - 44)

    for poly in LAND:
        pts = [proj(lon, lat) for lon, lat in poly]
        pen.polygon(pts, fill=(150, 185, 140), outline=(110, 150, 105))
    nudges = {3: (-8, -4), 8: (-3, 7), 10: (9, 8), 11: (5, -7), 12: (-7, -3)}
    f = font(SANS_B, 8)
    for i, (lon, lat) in enumerate(PINS):
        px, py = proj(lon, lat)
        dx, dy = nudges.get(i, (0, 0))
        px, py = px + dx, py + dy
        pen.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED)
        put(px, py - 5, str(i + 1), f, (255, 255, 255), "ma")
    put(x + 8, y + h - 14, "Numbers match the cards above.", font(SANS, 8), GREY)


def also_block(x, y, w, h):
    put(x, y + 2, "ALSO ON FRIDAY - 33 MORE DATED STORIES", font(SANS_B, 10.5), RED)
    cols, rows = 4, 9
    colw = w / cols
    pitch = (h - 24) / rows
    f = font(SANS, 8.8)
    nf = font(SANS_B, 8.8)
    for i, item in enumerate(ALSO):
        col, row = divmod(i, rows)
        cx, cy = x + col * colw, y + 20 + row * pitch
        put(cx, cy, f"{14 + i}.", nf, NAVY)
        lines = wrap_lines(item, f, colw - 28, 2)
        for j, ln in enumerate(lines):
            put(cx + 24, cy + j * 8.2, ln, f, INK)


def numbers_band(y):
    pen.rectangle([MARGIN, y, W - MARGIN, y + 36], fill=NAVY)
    bw = CONTENT_W / len(NUMBERS)
    for i, (big, small) in enumerate(NUMBERS):
        cx = MARGIN + i * bw + bw / 2
        if i:
            pen.line([MARGIN + i * bw, y + 5, MARGIN + i * bw, y + 31], fill=(70, 90, 130), width=1)
        put(cx, y + 4, big, fitted(big, bw - 8, 16), (255, 255, 255), "ma")
        put(cx, y + 23, small, fitted(small, bw - 6, 7.5), (180, 200, 230), "ma")


def date_check(y):
    put(MARGIN, y, "DATE CHECK - WHAT WAS KEPT OUT, AND WHY", font(SANS_B, 11), RED)
    cols = [
        ("EARLIER DAYS - EXCLUDED", DATE_EARLIER),
        ("FUTURE DAYS - NOT YET", DATE_FUTURE),
        ("HOUR NOT PROVEN", DATE_HOUR),
    ]
    colw = CONTENT_W / 3
    for i, (head, body) in enumerate(cols):
        cx = MARGIN + i * colw
        put(cx, y + 16, head, font(SANS_B, 8.5), NAVY)
        para(cx, y + 29, body, font(SANS, 8.3), colw - 12, 5, 9.5, (60, 60, 60))
    hy = y + 82
    put(MARGIN, hy + 2, "HOW SURE:", font(SANS_B, 8.5), INK)
    x = MARGIN + 62
    for tier, note in (("OFFICIAL", "govt / court / federation"), ("CONFIRMED", "2+ outlets"),
                       ("REPORTED", "single outlet"), ("DUE", "scheduled later Fri")):
        x += tier_chip(x, hy, tier, 7.5) + 4
        put(x, hy + 2, note, font(SANS, 8), GREY)
        x += measure(note, font(SANS, 8)) + 12
    put(W - MARGIN, hy + 2, "No CLAIM-tier story is counted.", font(SANS_B, 8), RED, "ra")


def footer(y):
    pen.line([MARGIN, y, W - MARGIN, y], fill=INK, width=1)
    put(MARGIN, y + 4, "Compiled Fri 4 Dec, early afternoon UTC+8. DUE = scheduled later Friday. Market figures are intraday. "
                       "Every story names its source; exclusions above keep the date honest.", font(SANS, 8), GREY)
    put(W - MARGIN, y + 4, "46 stories", font(SANS_B, 8), NAVY, "ra")


def main():
    masthead()
    region_chips(124)
    timeline(146)
    gy = grid(196)
    why_band(gy + 6)
    my = gy + 42
    world_map(MARGIN, my, 330, 172)
    also_block(MARGIN + 342, my, CONTENT_W - 342, 172)
    numbers_band(my + 180)
    date_check(my + 224)
    footer(1008)
    canvas.save("entry.png")
    print("saved entry.png")


if __name__ == "__main__":
    main()
