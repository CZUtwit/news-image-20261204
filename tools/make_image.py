#!/usr/bin/env python3
"""Draw the Friday 4 December 2026 world-news frontpage (1024x1024 PNG).

Deterministic: fixed layout, fixed data, no randomness, no network.
Every story was first reported (or is scheduled) on Fri 4 Dec 2026 in
some time zone; DATE CHECK lists what was kept out and why.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 64, 107)
RED = (176, 42, 30)
GOLD = (185, 138, 10)
GREEN = (24, 110, 60)
GREY = (105, 100, 92)
LIGHT = (236, 230, 216)
SKY = (196, 220, 238)
SEA = (120, 170, 205)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

TIER_COLORS = {
    "OFFICIAL": GREEN,
    "CONFIRMED": NAVY,
    "REPORTED": GOLD,
    "CLAIM": RED,
    "DUE": (120, 80, 160),
}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, font):
    return d.textlength(text, font=font)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, maxw, maxlines):
    words = s.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
            if len(lines) == maxlines:
                break
    if len(lines) < maxlines and cur:
        lines.append(cur)
    return lines[:maxlines]

def para(x, y, s, font, maxw, maxlines, lh, fill=INK):
    for i, ln in enumerate(wrap(s, font, maxw, maxlines)):
        text(x, y + i * lh, ln, font, fill)
    return y + len(wrap(s, font, maxw, maxlines)) * lh

def badge(x, y, label, color, font_size=9):
    f = F(SANS_B, font_size)
    w = tw(label, f) + 10
    d.rounded_rectangle([x, y, x + w, y + font_size + 6], 3, fill=color)
    text(x + 5, y + 3, label, f, (255, 255, 255))
    return w

def fit_font(txt, max_w, start):
    size = start
    while size > 5 and tw(txt, F(SANS_B, size)) > max_w:
        size -= 0.5
    return F(SANS_B, size)


def big_badge(cx, cy, r, big, small, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    f1 = fit_font(big, 2 * r - 5, 15)
    f2 = fit_font(small, 2 * r - 4, 7.5)
    text(cx, cy - 11, big, f1, (255, 255, 255), "ma")
    text(cx, cy + 5, small, f2, (255, 255, 255), "ma")

# ---------------------------------------------------------------- data
# (place, field, tier, badge_big, badge_small, title, body, source, scene)
MAIN = [
    ("KYIV", "WAR", "OFFICIAL", "13", "DEAD",
     "Kyiv mourns: flags half-mast on Friday",
     "City marks a day of mourning for 13 civilians killed Dec 2-3; entertainment banned across the capital.",
     "Kyiv city admin", "kyiv"),
    ("PYONGYANG", "DIPLOMACY", "OFFICIAL", "DAWN", "HOME",
     "Kim Jong Un home at dawn after China visit",
     "KCNA: private train reached Pyongyang early Fri; ties with Beijing moved to a 'new higher stage'.",
     "KCNA via Reuters", "train"),
    ("TOKYO-SEOUL", "MARKETS", "CONFIRMED", "-0.8%", "KOSPI",
     "Asia whipsaws as AI doubts resurface",
     "Early gains reversed: Nikkei -0.6% off a one-month top, Kospi -0.8% after +2.7%; caution before US jobs.",
     "Reuters, WSJ", "chart"),
    ("MUMBAI", "CENTRAL BANK", "OFFICIAL", "6.00%", "+50BP",
     "RBI hikes repo rate 50bp to 6.00%",
     "Surprise front-load: consensus was +25bp. Stance stays calibrated tightening.",
     "RBI via Forbes India", "bank"),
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
    ("VISAKHAPATNAM", "DEFENCE", "OFFICIAL", "4PM", "IST",
     "Navy Day show: warships off RK Beach",
     "OpDemo from 16:00 IST marks Navy Day (1971 Operation Trident).",
     "Eastern Naval Cmd, IANS", "ship"),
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

TIMELINE = [
    ("04:30", "RBI decision"),
    ("09:00", "Paris talks"),
    ("09:30", "F1 FP1"),
    ("12:55", "Falcon 9"),
    ("13:30", "US jobs"),
    ("20:02", "NROL-132"),
]

NUMBERS = [
    ("13", "KYIV DEAD MOURNED"),
    ("$51,835", "BITCOIN, -3.5%"),
    ("6.00%", "RBI REPO +50BP"),
    ("+86k", "US JOBS CONSENSUS"),
    ("100mm", "PHILIPPINES RAIN"),
    ("5-3", "CHESS SCORE"),
    ("1.15m", "GAMBIA VOTERS"),
    ("40", "PARIS NATIONS"),
    ("9,194.8", "ASX200 MIDDAY"),
]

REGIONS = ["EUROPE", "MIDDLE EAST", "AFRICA", "SOUTH ASIA", "SE ASIA",
           "EAST ASIA", "OCEANIA", "N. AMERICA", "LATIN AMERICA",
           "SPACE", "GLOBAL"]

DATE_EARLIER = ("Kyiv strikes Dec 2-3 (mourning Fri counted) · Rajya Sabha bills Dec 3 · "
                "Corum M5.5 quake Dec 3 · Chess Game 8 Dec 3 · EU Meta finding Dec 3 · "
                "UBS billionaires Dec 3 · Nepal 3,915 declared Dec 3 · WMO El Nino Dec 3 · "
                "UP sugarcane Dec 3 · boxing finals Dec 3 · Kharkiv bus Dec 2 · Sudan drones Dec 1-2")
DATE_FUTURE = ("Gambia votes Sat · F1 qualifying Sat, race Sun · WBBL final Sat · "
               "Hasan execution Sat · Fed decision Wed Dec 9 · Eisenkot deadline Dec 6 · "
               "F2 sprint Sat, feature Sun · snooker semis Sat")
DATE_HOUR = ("Day certain, hour not pinned: Woolworths ruling · Premier AGM · "
             "UK-EU legal texts · Oyo arrest reports")

WHY = ("Mumbai's surprise 50bp hike and Washington's jobs print set the week's risk tone, "
       "while Kyiv's mourning and Paris's shadow-fleet talks show the war's two fronts: grief at home, pressure at sea.")

# ---------------------------------------------------------------- scenes
def scene_box(x, y, w, h, sky=SKY):
    d.rectangle([x, y, x + w, y + h], fill=sky, outline=(180, 172, 155))

def sc_kyiv(x, y, w, h):
    scene_box(x, y, w, h, (210, 216, 228))
    px = x + w * 0.30
    d.line([px, y + 6, px, y + h - 8], fill=INK, width=3)
    d.rectangle([px, y + h * 0.34, px + w * 0.34, y + h * 0.48], fill=(60, 110, 200))
    d.rectangle([px, y + h * 0.48, px + w * 0.34, y + h * 0.62], fill=(240, 200, 40))
    for i in range(3):
        cx = x + w * (0.55 + i * 0.15)
        d.rectangle([cx - 4, y + h - 22, cx + 4, y + h - 8], fill=(255, 255, 255), outline=GREY)
        d.ellipse([cx - 3, y + h - 30, cx + 3, y + h - 21], fill=(245, 160, 40))
    d.line([x + 4, y + h - 8, x + w - 4, y + h - 8], fill=GREY, width=2)

def sc_train(x, y, w, h):
    scene_box(x, y, w, h, (250, 225, 190))
    d.ellipse([x + w * 0.72, y + 6, x + w * 0.72 + 26, y + 32], fill=(250, 180, 60))
    by = y + h - 26
    d.rounded_rectangle([x + 8, by - 20, x + w - 26, by], 4, fill=(40, 90, 60))
    d.polygon([(x + w - 26, by - 20), (x + w - 6, by - 8), (x + w - 26, by)], fill=(40, 90, 60))
    for i in range(4):
        wx = x + 16 + i * (w - 60) / 4
        d.rectangle([wx, by - 15, wx + 12, by - 6], fill=(220, 240, 250))
    for i in range(3):
        cx = x + 20 + i * (w - 40) / 2.4
        d.ellipse([cx - 6, by, cx + 6, by + 10], fill=INK)
    d.line([x + 4, by + 10, x + w - 4, by + 10], fill=INK, width=3)

def sc_chart(x, y, w, h):
    scene_box(x, y, w, h, (245, 245, 240))
    vals = [("NKY", -0.6), ("KOS", -0.8), ("MSCI", -0.5), ("SHG", 0.1), ("HSI", -0.1), ("ASX", 0.8)]
    base = y + h * 0.55
    d.line([x + 6, base, x + w - 6, base], fill=GREY, width=1)
    bw = (w - 24) / len(vals)
    f = F(SANS_B, 7)
    for i, (lab, v) in enumerate(vals):
        bx = x + 12 + i * bw
        bh = abs(v) * h * 0.42
        col = GREEN if v >= 0 else RED
        if v >= 0:
            d.rectangle([bx, base - bh, bx + bw - 6, base], fill=col)
        else:
            d.rectangle([bx, base, bx + bw - 6, base + bh], fill=col)
        text(bx + (bw - 6) / 2, y + h - 11, lab, f, INK, "ma")
    pts = [(x + 10, y + h * 0.30), (x + w * 0.35, y + h * 0.16),
           (x + w * 0.55, y + h * 0.38), (x + w * 0.78, y + h * 0.28),
           (x + w - 10, y + h * 0.44)]
    d.line(pts, fill=NAVY, width=2)

def sc_bank(x, y, w, h):
    scene_box(x, y, w, h, (238, 232, 214))
    d.polygon([(x + w * 0.5, y + 6), (x + 10, y + h * 0.30), (x + w - 10, y + h * 0.30)], fill=NAVY)
    for i in range(4):
        cx = x + 14 + i * (w - 28) / 3.6
        d.rectangle([cx, y + h * 0.34, cx + 8, y + h - 14], fill=(250, 250, 250), outline=GREY)
    d.rectangle([x + 6, y + h - 12, x + w - 6, y + h - 6], fill=NAVY)
    text(x + w * 0.5, y + 9, "%", F(SANS_B, 11), (255, 255, 255), "ma")

def sc_jobs(x, y, w, h):
    scene_box(x, y, w, h, (225, 235, 245))
    bx, by = x + w * 0.24, y + h * 0.34
    d.rounded_rectangle([bx, by, bx + w * 0.52, by + h * 0.48], 5, fill=(140, 90, 40))
    d.rectangle([bx + w * 0.16, by - 9, bx + w * 0.36, by], outline=(140, 90, 40), width=3)
    d.rectangle([bx, by + h * 0.20, bx + w * 0.52, by + h * 0.27], fill=(110, 68, 28))
    d.rectangle([bx + w * 0.22, by + h * 0.17, bx + w * 0.30, by + h * 0.30], fill=GOLD)

def sc_rocket(x, y, w, h):
    scene_box(x, y, w, h, (30, 42, 74))
    for sx, sy in [(0.12, 0.2), (0.8, 0.15), (0.65, 0.35), (0.25, 0.45), (0.9, 0.5)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3], fill=(255, 255, 255))
    cx = x + w * 0.5
    d.polygon([(cx, y + 5), (cx - 9, y + h * 0.42), (cx + 9, y + h * 0.42)], fill=(240, 240, 240))
    d.rectangle([cx - 9, y + h * 0.42, cx + 9, y + h * 0.72], fill=(240, 240, 240))
    d.ellipse([cx - 4, y + h * 0.46, cx + 4, y + h * 0.56], fill=NAVY)
    d.polygon([(cx - 9, y + h * 0.72), (cx - 18, y + h * 0.86), (cx - 9, y + h * 0.86)], fill=RED)
    d.polygon([(cx + 9, y + h * 0.72), (cx + 18, y + h * 0.86), (cx + 9, y + h * 0.86)], fill=RED)
    d.polygon([(cx - 6, y + h * 0.74), (cx + 6, y + h * 0.74), (cx, y + h - 3)], fill=(250, 170, 40))

def sc_rain(x, y, w, h):
    scene_box(x, y, w, h, (200, 214, 230))
    d.ellipse([x + w * 0.18, y + 5, x + w * 0.55, y + h * 0.42], fill=(120, 130, 145))
    d.ellipse([x + w * 0.42, y + 3, x + w * 0.80, y + h * 0.40], fill=(105, 116, 132))
    for i in range(6):
        rx = x + w * (0.16 + i * 0.13)
        d.line([rx, y + h * 0.44, rx - 4, y + h * 0.66], fill=NAVY, width=2)
    for i in range(3):
        wy = y + h - 6 - i * 5
        d.arc([x + 6 + i * 8, wy - 8, x + w * 0.5, wy + 4], 180, 360, fill=SEA, width=2)
        d.arc([x + w * 0.45, wy - 8, x + w - 6 - i * 8, wy + 4], 180, 360, fill=SEA, width=2)

def sc_f1(x, y, w, h):
    scene_box(x, y, w, h, (250, 230, 200))
    by = y + h - 16
    d.line([x + 4, by + 8, x + w - 4, by + 8], fill=INK, width=2)
    d.polygon([(x + 8, by), (x + w * 0.34, by - 4), (x + w * 0.44, by - 13),
               (x + w * 0.62, by - 13), (x + w * 0.72, by - 4), (x + w - 10, by)], fill=RED)
    d.rectangle([x + w * 0.46, by - 19, x + w * 0.60, by - 12], fill=(40, 40, 40))
    d.rectangle([x + 4, by - 16, x + 12, by - 4], fill=(40, 40, 40))
    for wx in (x + w * 0.22, x + w * 0.78):
        d.ellipse([wx - 8, by - 6, wx + 8, by + 8], fill=INK)
        d.ellipse([wx - 3, by - 1, wx + 3, by + 4], fill=(200, 200, 200))

def sc_chess(x, y, w, h):
    scene_box(x, y, w, h, (240, 236, 224))
    sq = min(w, h) * 0.16
    ox, oy = x + w * 0.58, y + h - sq * 4 - 4
    for r in range(4):
        for c in range(4):
            col = (90, 70, 50) if (r + c) % 2 else (235, 228, 210)
            d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq], fill=col)
    kx, ky = x + w * 0.26, y + h * 0.16
    d.polygon([(kx, ky + h * 0.62), (kx, ky + h * 0.30), (kx + 12, ky + h * 0.12),
               (kx + 26, ky + h * 0.10), (kx + 30, ky + h * 0.24), (kx + 20, ky + h * 0.34),
               (kx + 24, ky + h * 0.62)], fill=(35, 35, 35))
    d.rectangle([kx - 4, ky + h * 0.62, kx + 28, ky + h * 0.70], fill=(35, 35, 35))
    d.ellipse([kx + 18, ky + h * 0.17, kx + 22, ky + h * 0.21], fill=(255, 255, 255))

def sc_ballot(x, y, w, h):
    scene_box(x, y, w, h, (228, 240, 222))
    bx, by = x + w * 0.28, y + h * 0.36
    d.rectangle([bx, by, bx + w * 0.44, by + h * 0.50], fill=(250, 250, 250), outline=INK, width=2)
    d.rectangle([bx + w * 0.08, by - 4, bx + w * 0.36, by + 3], fill=INK)
    d.rectangle([bx + w * 0.13, by - h * 0.30, bx + w * 0.31, by - 4], fill=(255, 255, 255), outline=GREY)
    d.line([bx + w * 0.17, by - h * 0.20, bx + w * 0.21, by - h * 0.13], fill=GREEN, width=3)
    d.line([bx + w * 0.21, by - h * 0.13, bx + w * 0.28, by - h * 0.26], fill=GREEN, width=3)

def sc_ship(x, y, w, h):
    scene_box(x, y, w, h, (205, 228, 242))
    by = y + h - 18
    d.polygon([(x + 8, by - 12), (x + w - 8, by - 12), (x + w - 20, by), (x + 20, by)], fill=(70, 80, 95))
    d.rectangle([x + w * 0.30, by - 26, x + w * 0.55, by - 12], fill=(90, 100, 115))
    d.line([x + w * 0.62, by - 12, x + w * 0.62, by - 30], fill=INK, width=2)
    d.polygon([(x + w * 0.62, by - 30), (x + w * 0.62 + 12, by - 26), (x + w * 0.62, by - 22)], fill=(240, 140, 40))
    for i in range(3):
        d.arc([x + 6 + i * w * 0.3, by - 4, x + 6 + i * w * 0.3 + w * 0.26, by + 6], 180, 360, fill=SEA, width=2)

def sc_scales(x, y, w, h):
    scene_box(x, y, w, h, (242, 238, 228))
    cx = x + w * 0.5
    d.line([cx, y + 8, cx, y + h - 10], fill=INK, width=3)
    d.line([x + w * 0.16, y + h * 0.24, x + w * 0.84, y + h * 0.24], fill=INK, width=3)
    d.ellipse([cx - 4, y + 5, cx + 4, y + 13], fill=GOLD)
    for sx in (x + w * 0.16, x + w * 0.84):
        d.line([sx, y + h * 0.24, sx - 11, y + h * 0.52], fill=INK, width=1)
        d.line([sx, y + h * 0.24, sx + 11, y + h * 0.52], fill=INK, width=1)
        d.arc([sx - 13, y + h * 0.44, sx + 13, y + h * 0.64], 0, 180, fill=GOLD, width=3)
    d.rectangle([cx - 14, y + h - 10, cx + 14, y + h - 5], fill=INK)

def sc_tanker(x, y, w, h):
    scene_box(x, y, w, h, (210, 224, 238))
    by = y + h - 16
    d.polygon([(x + 6, by - 14), (x + w - 6, by - 14), (x + w - 16, by), (x + 16, by)], fill=(60, 60, 60))
    for i in range(3):
        tx = x + 14 + i * (w - 40) / 3
        d.rectangle([tx, by - 22, tx + (w - 40) / 3 - 6, by - 14], fill=(150, 60, 40))
    d.rectangle([x + w - 26, by - 30, x + w - 12, by - 14], fill=(230, 230, 230), outline=GREY)
    d.arc([x + 6, by - 4, x + w * 0.4, by + 6], 180, 360, fill=SEA, width=2)
    d.arc([x + w * 0.55, by - 4, x + w - 6, by + 6], 180, 360, fill=SEA, width=2)

SCENES = {"kyiv": sc_kyiv, "train": sc_train, "chart": sc_chart, "bank": sc_bank,
          "jobs": sc_jobs, "rocket": sc_rocket, "rain": sc_rain, "f1": sc_f1,
          "chess": sc_chess, "ballot": sc_ballot, "ship": sc_ship,
          "scales": sc_scales, "tanker": sc_tanker}

# ---------------------------------------------------------------- layout
MX = 18
CW = W - 2 * MX

def masthead():
    d.line([MX, 12, MX + CW, 12], fill=INK, width=3)
    text(MX, 18, "THE WORLD IN ONE PAGE", F(SANS_B, 13), RED)
    text(MX + CW, 18, "45 STORIES - 11 REGIONS - 13 FIELDS", F(SANS_B, 11), NAVY, "ra")
    text(W // 2, 34, "FRIDAY 4 DECEMBER 2026", F(SERIF_B, 39), INK, "ma")
    text(W // 2, 80, "KYIV MOURNS  -  KIM HOME AT DAWN  -  ASIA WHIPSAWS", F(SANS_B, 15), RED, "ma")
    text(W // 2, 100, "RBI hikes 50bp to 6%, US jobs due, two Falcon 9s, F1 finale opens, Gambia votes tomorrow",
         F(SANS, 11), GREY, "ma")
    d.line([MX, 118, MX + CW, 118], fill=INK, width=1)

def chips(y):
    f = F(SANS_B, 9)
    x = MX
    for r in REGIONS:
        w = tw(r, f) + 12
        if x + w > MX + CW:
            break
        d.rounded_rectangle([x, y, x + w, y + 16], 8, outline=NAVY, width=1)
        text(x + w / 2, y + 3, r, f, NAVY, "ma")
        x += w + 6

def timeline(y):
    text(MX, y, "FRIDAY IN UTC", F(SANS_B, 10), RED)
    x0, x1 = MX + 96, MX + CW - 30
    d.line([x0, y + 8, x1, y + 8], fill=INK, width=2)
    slots = [0.05, 0.23, 0.41, 0.59, 0.77, 0.95]
    for (lab, what), fr in zip(TIMELINE, slots):
        px = x0 + (x1 - x0) * fr
        d.ellipse([px - 4, y + 4, px + 4, y + 12], fill=RED)
        text(px, y + 15, lab, F(SANS_B, 10), INK, "ma")
        text(px, y + 27, what, F(SANS, 8.5), GREY, "ma")

def card(x, y, w, h, item, num, large):
    place, field, tier, bb, bs, title, body, source, scene = item
    d.rounded_rectangle([x, y, x + w, y + h], 5, fill=(255, 255, 255), outline=(190, 182, 165))
    hh = 17 if large else 15
    d.rounded_rectangle([x, y, x + w, y + hh], 5, fill=NAVY)
    d.rectangle([x, y + hh - 5, x + w, y + hh], fill=NAVY)
    tc = TIER_COLORS[tier]
    tf = F(SANS_B, 7.5)
    head = f"{num} {place} - {field}"
    hf = fit_font(head, w - tw(tier, tf) - 24, 9 if large else 7.5)
    text(x + 6, y + 3, head, hf, (255, 255, 255))
    twd = tw(tier, tf) + 8
    d.rounded_rectangle([x + w - twd - 4, y + 3, x + w - 4, y + hh - 3], 3, fill=tc)
    text(x + w - twd, y + 4, tier, tf, (255, 255, 255))
    sh = 72 if large else 34
    SCENES[scene](x + 5, y + hh + 4, w - 10, sh)
    big_badge(x + w - 26, y + hh + sh - (20 if large else 16), 19 if large else 15, bb, bs, RED)
    ty = y + hh + sh + (8 if large else 6)
    tf2 = F(SANS_B, 13.5 if large else 11)
    tlh = 16 if large else 12.5
    tlines = wrap(title, tf2, w - 12, 2)
    for i, ln in enumerate(tlines):
        text(x + 6, ty + i * tlh, ln, tf2, INK)
    by = ty + len(tlines) * tlh + 2
    bf = F(SANS, 10.5 if large else 9.5)
    blh = 12.5 if large else 11
    blines = wrap(body, bf, w - 12, 2)
    for i, ln in enumerate(blines):
        text(x + 6, by + i * blh, ln, bf, (50, 50, 50))
    text(x + 6, by + len(blines) * blh + 2, "Source: " + source, F(SANS, 8), GREY)

def grid(y):
    gap = 6
    w3 = (CW - 2 * gap) / 3
    for i in range(3):
        card(MX + i * (w3 + gap), y, w3, 186, MAIN[i], i + 1, True)
    w5 = (CW - 4 * gap) / 5
    for i in range(5):
        card(MX + i * (w5 + gap), y + 192, w5, 122, MAIN[3 + i], 4 + i, False)
    for i in range(5):
        card(MX + i * (w5 + gap), y + 320, w5, 122, MAIN[8 + i], 9 + i, False)
    return y + 442

def why_band(y):
    d.rectangle([MX, y, MX + CW, y + 30], fill=(255, 248, 220), outline=GOLD)
    text(MX + 8, y + 3, "WHY IT MATTERS", F(SANS_B, 10), RED)
    para(MX + 8, y + 15, WHY, F(SANS, 9.5), CW - 16, 1, 11, INK)

LAND = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 62), (-78, 58),
     (-65, 50), (-60, 46), (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30),
     (-89, 29), (-94, 29), (-97, 26), (-97, 22), (-94, 17), (-87, 13), (-83, 9), (-79, 9),
     (-83, 15), (-88, 16), (-92, 15), (-97, 16), (-102, 18), (-105, 20), (-110, 24),
     (-114, 29), (-117, 33), (-122, 37), (-124, 46), (-130, 54), (-140, 60), (-155, 60), (-165, 60)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8), (-39, -13),
     (-40, -20), (-48, -26), (-52, -33), (-58, -39), (-65, -41), (-67, -46), (-68, -50),
     (-71, -54), (-74, -50), (-73, -44), (-73, -37), (-71, -30), (-70, -20), (-75, -15),
     (-79, -8), (-81, -4), (-80, 1), (-77, 4)],
    [(-9, 43), (-2, 44), (-5, 48), (-1, 50), (3, 51), (7, 54), (8, 57), (12, 56), (18, 56),
     (20, 54), (24, 58), (28, 59), (30, 60), (25, 66), (18, 69), (12, 65), (5, 60), (5, 58),
     (0, 52), (-2, 50), (-5, 48), (-2, 44), (-9, 43)],
    [(-17, 15), (-10, 5), (-5, 5), (3, 6), (9, 4), (13, -1), (12, -6), (13, -12), (12, -18),
     (14, -22), (16, -28), (19, -34), (26, -34), (31, -29), (35, -24), (36, -18), (40, -10),
     (41, -2), (48, 5), (51, 10), (44, 11), (38, 20), (35, 24), (32, 31), (22, 33), (10, 34),
     (0, 36), (-6, 35), (-10, 29), (-15, 24)],
    [(28, 41), (36, 36), (44, 29), (48, 30), (50, 25), (55, 24), (59, 22), (61, 25), (66, 25),
     (72, 20), (77, 8), (80, 13), (86, 20), (89, 22), (92, 16), (98, 10), (100, 6), (103, 2),
     (108, 12), (110, 20), (114, 22), (120, 25), (122, 31), (126, 34), (129, 33), (135, 35),
     (140, 40), (142, 50), (155, 52), (162, 60), (178, 65), (170, 70), (150, 72), (130, 72),
     (110, 74), (90, 75), (75, 72), (68, 69), (55, 68), (45, 68), (35, 65), (30, 60), (28, 50)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (129, -32), (132, -32),
     (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (151, -24), (149, -20), (146, -19), (143, -15), (142, -11), (142, -17), (136, -15),
     (135, -12), (132, -11), (126, -14), (122, -17), (117, -20)],
]
PINS = [(30.5, 50.4), (125.8, 39.0), (139.7, 35.7), (72.9, 19.1), (-77.0, 38.9),
        (-80.6, 28.5), (121.0, 14.6), (54.4, 24.4), (6.1, 46.2), (-16.6, 13.5),
        (83.3, 17.7), (4.3, 52.1), (2.35, 48.9)]

def world_map(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 244), outline=(180, 172, 155))
    text(x + 6, y + 4, "WHERE THE 13 MAIN STORIES SIT", F(SANS_B, 9), NAVY)
    mx0, my0, mw, mh = x + 8, y + 20, w - 16, h - 40
    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * mw, my0 + (75 - lat) / 135 * mh)
    for poly in LAND:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(170, 195, 150), outline=(120, 150, 105))
    f = F(SANS_B, 8)
    nudges = {3: (-8, -4), 8: (-3, 7), 10: (9, 8), 11: (5, -7), 12: (-7, -3)}
    for i, (lon, lat) in enumerate(PINS):
        px, py = proj(lon, lat)
        dx, dy = nudges.get(i, (0, 0))
        px, py = px + dx, py + dy
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255))
        text(px, py - 5, str(i + 1), f, (255, 255, 255), "ma")
    text(x + 6, y + h - 14, "Numbers match the cards above.", F(SANS, 8), GREY)

def also_block(x, y, w, h):
    text(x, y, "ALSO ON FRIDAY - 32 MORE DATED STORIES", F(SANS_B, 11), RED)
    d.line([x, y + 15, x + w, y + 15], fill=INK, width=1)
    cols = 4
    colw = w / cols
    rows = (len(ALSO) + cols - 1) // cols
    pitch = (h - 22) / rows
    f = F(SANS, 9.3)
    fn = F(SANS_B, 9.3)
    for i, s in enumerate(ALSO):
        c, r = divmod(i, rows)
        cx = x + c * colw + 2
        cy = y + 20 + r * pitch
        text(cx, cy, f"{i + 14}.", fn, NAVY)
        lines = wrap(s, f, colw - 26, 2)
        for j, ln in enumerate(lines):
            text(cx + 24, cy + j * 9.5, ln, f, INK)

def numbers_band(y):
    d.rectangle([MX, y, MX + CW, y + 38], fill=NAVY)
    bw = CW / len(NUMBERS)
    for i, (big, small) in enumerate(NUMBERS):
        cx = MX + bw * i + bw / 2
        text(cx, y + 4, big, F(SANS_B, 14), (255, 255, 255), "ma")
        text(cx, y + 23, small, F(SANS_B, 7), (200, 220, 240), "ma")
        if i:
            d.line([MX + bw * i, y + 6, MX + bw * i, y + 32], fill=(90, 130, 170), width=1)

def date_check(y):
    text(MX, y, "DATE CHECK - WHAT WAS KEPT OUT, AND WHY", F(SANS_B, 11), RED)
    d.line([MX, y + 15, MX + CW, y + 15], fill=INK, width=1)
    cols = [("EARLIER DAYS - EXCLUDED", DATE_EARLIER),
            ("FUTURE DAYS - NOT YET", DATE_FUTURE),
            ("HOUR NOT PROVEN", DATE_HOUR)]
    colw = CW / 3
    for i, (head, body) in enumerate(cols):
        cx = MX + i * colw + (6 if i else 0)
        text(cx, y + 19, head, F(SANS_B, 8.5), NAVY)
        para(cx, y + 31, body, F(SANS, 8.3), colw - 12, 5, 10, (60, 60, 60))
    hy = y + 84
    text(MX, hy, "HOW SURE:", F(SANS_B, 9), INK)
    x = MX + 62
    for lab, desc in [("OFFICIAL", "govt / court / federation"), ("CONFIRMED", "2+ outlets"),
                      ("REPORTED", "single outlet"), ("DUE", "scheduled later Fri")]:
        x += badge(x, hy - 1, lab, TIER_COLORS[lab], 8) + 4
        text(x, hy + 1, desc, F(SANS, 8.5), GREY)
        x += tw(desc, F(SANS, 8.5)) + 14
    text(MX + CW, hy + 1, "No CLAIM-tier story is counted.", F(SANS, 8.5), RED, "ra")

def footer(y):
    d.line([MX, y, MX + CW, y], fill=INK, width=1)
    text(MX, y + 4, "Compiled Fri 4 Dec, midday UTC+8. DUE = scheduled later Friday. Market figures are intraday. "
                    "Every story names its source; exclusions above keep the date honest.",
         F(SANS, 8.5), GREY)
    text(MX + CW, y + 4, "45 stories", F(SANS_B, 8.5), NAVY, "ra")

def main():
    masthead()
    chips(124)
    timeline(146)
    gy = grid(192)
    why_band(gy + 6)
    my = gy + 44
    world_map(MX, my, 330, 176)
    also_block(MX + 342, my, CW - 342, 176)
    numbers_band(my + 184)
    date_check(my + 230)
    footer(1008)
    img.save("entry.png", format="PNG")
    print("saved entry.png")

if __name__ == "__main__":
    main()
