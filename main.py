#!/usr/bin/env python3
"""Saturday 5 December 2026 - a one-page world front page drawn with PIL."""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (13, 33, 64); NAVY2 = (20, 52, 96); GOLD = (212, 160, 32)
CREAM = (246, 241, 228); PAPER = (255, 253, 247); INK = (24, 28, 36)
MUT = (92, 98, 108); LINE = (198, 190, 170); RED = (178, 34, 34)
TEAL = (0, 112, 112); ORANGE = (214, 102, 22); GREEN = (34, 120, 62)
PURPLE = (96, 62, 140); SKY = (86, 150, 200)

FONT_DIRS = ["/usr/share/fonts/truetype/liberation", "/usr/share/fonts/truetype/noto",
             "/usr/share/fonts/truetype/dejavu"]
def font(names, size):
    for d in FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()

SERIF_B = ["LiberationSerif-Bold.ttf", "NotoSerif-Bold.ttf", "DejaVuSerif-Bold.ttf"]
SERIF = ["LiberationSerif-Regular.ttf", "NotoSerif-Regular.ttf", "DejaVuSerif.ttf"]
SANS_B = ["LiberationSans-Bold.ttf", "NotoSans-Bold.ttf", "DejaVuSans-Bold.ttf"]
SANS = ["LiberationSans-Regular.ttf", "NotoSans-Regular.ttf", "DejaVuSans.ttf"]

def F(kind, size):
    return font({"sb": SERIF_B, "s": SERIF, "b": SANS_B, "n": SANS}[kind], size)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

def para(x, y, s, fnt, maxw, lh, fill=INK, maxlines=99):
    for i, ln in enumerate(wrap(s, fnt, maxw)[:maxlines]):
        text(x, y + i * lh, ln, fnt, fill)
    return y + min(len(wrap(s, fnt, maxw)), maxlines) * lh

def chip(x, y, s, bg):
    f = F("b", 9); w = d.textlength(s, font=f) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], 7, fill=bg)
    text(x + w / 2, y + 2, s, f, (255, 255, 255), "ma")
    return x + w

def card(x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=PAPER, outline=LINE, width=1)
    d.rounded_rectangle([x, y, x + w, y + 5], 2, fill=accent)

# ---------- vector art helpers ----------
def art_ballot(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(224, 238, 226))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=GREEN)
    bx, by = x + w // 2 - 52, y + 26
    d.rectangle([bx, by, bx + 104, by + 38], fill=(255, 255, 255), outline=NAVY, width=2)
    d.rectangle([bx + 18, by + 8, bx + 86, by + 13], fill=NAVY)
    d.rectangle([bx + 30, by - 22, bx + 74, by + 9], fill=(255, 255, 255), outline=NAVY, width=2)
    d.line([bx + 38, by - 14, bx + 47, by - 5], fill=RED, width=4)
    d.line([bx + 47, by - 5, bx + 66, by - 19], fill=RED, width=4)
    for i, c in enumerate([RED, GOLD, TEAL, PURPLE]):
        cx = x + 34 + i * 22
        d.ellipse([cx, y + 12, cx + 14, y + 26], fill=c)
    text(x + w - 14, y + 10, "1.1M+", F("b", 22), NAVY, "ra")

def art_power(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 38, 66))
    for i in range(18):
        sx, sy = x + 12 + (i * 53) % (w - 24), y + 7 + (i * 29) % 30
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 230, 150))
    tx = x + 66
    d.line([tx, y + h, tx + 22, y + 16], fill=(200, 210, 225), width=3)
    d.line([tx + 64, y + h, tx + 42, y + 16], fill=(200, 210, 225), width=3)
    for yy in (y + 30, y + 48):
        d.line([tx + 6, yy, tx + 58, yy], fill=(200, 210, 225), width=3)
    d.line([tx + 32, y + 16, x + w - 20, y + 26], fill=GOLD, width=2)
    # lightning bolt
    bx = x + w - 92
    d.polygon([(bx + 26, y + 8), (bx, y + 42), (bx + 18, y + 42),
               (bx + 6, y + h - 6), (bx + 44, y + 34), (bx + 25, y + 34)], fill=(255, 205, 40))
    text(x + 14, y + h - 26, "28th blackout", F("b", 15), (255, 255, 255))

def art_court(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 214))
    d.polygon([(x + 26, y + 24), (x + w // 2, y + 6), (x + w - 26, y + 24)], fill=NAVY)
    for i in range(5):
        cx = x + 44 + i * ((w - 104) // 4)
        d.rectangle([cx, y + 28, cx + 13, y + h - 16], fill=(255, 255, 255), outline=MUT)
    d.rectangle([x + 24, y + h - 16, x + w - 24, y + h - 8], fill=NAVY)
    d.rounded_rectangle([x + w // 2 - 62, y + 34, x + w // 2 + 62, y + 54], 5, fill=NAVY)
    text(x + w // 2, y + 37, "1961  ->  2026", F("b", 13), GOLD, "ma")

def art_strip(x, y, w, h, kind, bg):
    d.rectangle([x, y, x + w, y + h], fill=bg)
    cx, cy = x + 34, y + h // 2
    if kind == "plane":
        d.polygon([(cx - 22, cy + 6), (cx + 26, cy - 4), (cx + 30, cy + 2), (cx - 8, cy + 8)], fill=(255, 255, 255))
        d.polygon([(cx - 2, cy + 2), (cx - 14, cy - 14), (cx - 4, cy - 14), (cx + 8, cy)], fill=GOLD)
        d.line([x + 70, cy + 10, x + w - 16, cy + 10], fill=(255, 255, 255), width=2)
        d.line([x + w - 26, cy + 3, x + w - 16, cy + 10], fill=RED, width=3)
        d.line([x + w - 26, cy + 17, x + w - 16, cy + 10], fill=RED, width=3)
    elif kind == "dome":
        d.pieslice([cx - 24, cy - 16, cx + 24, cy + 22], 180, 360, fill=(255, 255, 255))
        d.rectangle([cx - 28, cy + 4, cx + 28, cy + 12], fill=GOLD)
        for i in range(4):
            d.line([x + 82 + i * 34, cy + 10, x + 82 + i * 34, cy - 8], fill=(255, 255, 255), width=3)
            d.ellipse([x + 77 + i * 34, cy - 16, x + 87 + i * 34, cy - 6], fill=(255, 255, 255))
    elif kind == "fire":
        d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=(255, 190, 40))
        for dx, dy in [(-24, 0), (24, 0), (0, -24), (0, 24), (-17, -17), (17, -17), (-17, 17), (17, 17)]:
            d.line([cx + dx * 0.75, cy + dy * 0.75, cx + dx, cy + dy], fill=(255, 140, 30), width=3)
        d.polygon([(x + w - 44, cy + 13), (x + w - 32, cy - 14), (x + w - 20, cy + 13)], fill=RED)
        d.polygon([(x + w - 38, cy + 13), (x + w - 32, cy - 4), (x + w - 26, cy + 13)], fill=(255, 180, 40))
        text(x + 66, cy - 10, "40C", F("b", 20), (255, 255, 255))
    elif kind == "storm":
        d.ellipse([cx - 26, cy - 14, cx + 10, cy + 10], fill=(255, 255, 255))
        d.ellipse([cx - 6, cy - 18, cx + 28, cy + 10], fill=(235, 240, 248))
        for i in range(5):
            lx = x + 78 + i * 28
            d.line([lx, cy - 10, lx - 8, cy + 12], fill=(160, 205, 255), width=3)
            d.ellipse([lx + 8, cy + 6, lx + 14, cy + 12], fill=(255, 255, 255))
    elif kind == "fuel":
        d.rectangle([cx - 16, cy - 16, cx + 12, cy + 15], fill=(255, 255, 255), outline=NAVY, width=2)
        d.rectangle([cx - 11, cy - 11, cx + 7, cy - 2], fill=SKY)
        d.line([cx + 12, cy - 8, cx + 24, cy + 2], fill=NAVY, width=3)
        d.line([x + 76, cy + 12, x + w - 18, cy + 12], fill=(255, 255, 255), width=3)
        for i in range(4):
            d.line([x + 84 + i * 34, cy + 12, x + 84 + i * 34, cy + 2 - i * 4], fill=GOLD, width=3)
    elif kind == "flags":
        for i, c in enumerate([GOLD, SKY, RED]):
            fx = x + 26 + i * 58
            d.line([fx, cy + 14, fx, cy - 15], fill=(255, 255, 255), width=3)
            d.polygon([(fx, cy - 15), (fx + 34, cy - 9), (fx, cy - 3)], fill=c)
        for i in range(6):
            d.ellipse([x + 24 + i * 34, cy + 8, x + 36 + i * 34, cy + 20], fill=(255, 255, 255))
    elif kind == "rome":
        for i in range(6):
            ax = x + 22 + i * 34
            d.arc([ax, cy - 14, ax + 24, cy + 14], 180, 360, fill=(255, 255, 255), width=3)
            d.line([ax, cy, ax, cy + 14], fill=(255, 255, 255), width=3)
            d.line([ax + 24, cy, ax + 24, cy + 14], fill=(255, 255, 255), width=3)
        d.line([x + 16, cy + 14, x + w - 16, cy + 14], fill=GOLD, width=3)
    elif kind == "ball":
        d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(255, 255, 255), outline=NAVY, width=2)
        d.polygon([(cx, cy - 7), (cx + 7, cy - 2), (cx + 4, cy + 6), (cx - 4, cy + 6), (cx - 7, cy - 2)], fill=NAVY)
        text(x + 62, cy - 11, "16 sides  -  2027", F("b", 15), (255, 255, 255))

# ---------- header ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.rectangle([0, 118, W, 123], fill=GOLD)
text(24, 12, "THE WORLD IN ONE DAY", F("b", 13), GOLD)
text(1000, 12, "SATURDAY EDITION  -  No. 339", F("b", 11), (190, 205, 230), "ra")
text(24, 30, "Saturday 5 December 2026", F("sb", 52), (255, 255, 255))
text(1000, 92, "Every story below is dated 5 Dec 2026", F("n", 12), (190, 205, 230), "ra")
text(24, 94, "One page. Eleven places. Sixteen more briefs.", F("n", 12), (220, 228, 242))

# subline: 4 leads
d.rectangle([0, 123, W, 149], fill=(255, 248, 224))
sub = "GAMBIA VOTES  •  UKRAINE DARKENS  •  FORT HOOD EXECUTION  •  DOHA OPENS"
text(512, 129, sub, F("b", 14), NAVY, "ma")

# ---------- timeline + numbers ----------
ty, th = 156, 58
card(24, ty, 596, th, NAVY)
text(36, ty + 7, "SATURDAY IN UTC", F("b", 11), NAVY)
events = [("00:00", "Sydney\nfire bans"), ("08:00", "Gambia\npolls"), ("12:30", "Chelsea-\nLiverpool"),
          ("17:00", "Meloni\nRome"), ("19:00", "Fort Hood\n1pm CST"), ("23:00", "Doha\nclose")]
d.line([48, ty + 32, 596, ty + 32], fill=LINE, width=2)
for i, (t, lab) in enumerate(events):
    ex = 72 + i * 100
    d.ellipse([ex - 5, ty + 27, ex + 5, ty + 37], fill=RED if i in (1, 4) else NAVY)
    text(ex, ty + 16, t, F("b", 10), INK, "ma")
    text(ex, ty + 40, lab.replace("\n", " "), F("n", 9), MUT, "ma")

card(632, ty, 368, th, GOLD)
text(644, ty + 6, "SATURDAY IN NUMBERS", F("b", 11), NAVY)
nums = [("1.1M+", "Gambia"), ("28th", "blackout"), ("65 yrs", "gap"),
        ("6 days", "SpiceJet"), ("24th", "Doha"), ("40C", "Sydney")]
for i, (n, lab) in enumerate(nums):
    nx = 644 + (i % 3) * 122; ny = ty + 24 + (i // 3) * 17
    text(nx, ny, n, F("b", 13), RED)
    text(nx + d.textlength(n + " ", font=F("b", 13)), ny + 2, lab, F("n", 8.5 if False else 9), MUT)

# ---------- 3 lead cards ----------
leads = [
 dict(pin="1", accent=GREEN, chip="TODAY", art=art_ballot,
      head="Gambia votes as Barrow seeks a third term",
      body="More than 1.1 million voters choose among seven candidates. UDP leader Darboe and challenger Bensouda lead the push to unseat the president. Observers watch the count.",
      why="Only the second vote since Jammeh's 2017 ouster - a test of a young democracy.",
      src="IEC / ECOWAS / Al Jazeera"),
 dict(pin="2", accent=NAVY2, chip="OFFICIAL", art=art_power,
      head="Ukraine faces all-day power cuts after grid strikes",
      body="Ukrenergo orders hourly outages nationwide after strikes on the grid. Rosatom floats a 5 Dec truce to fix Zaporizhzhia's 330kV line after its 28th blackout.",
      why="Winter strain grows while nuclear cooling runs on diesel generators.",
      src="Ukrenergo / IAEA / ISW"),
 dict(pin="3", accent=RED, chip="OFFICIAL", art=art_court,
      head="Fort Hood: first military execution since 1961",
      body="The Supreme Court denied a final stay on Friday. Ex-Major Nidal Hasan faces a firing squad at 1pm CST for the 2009 shooting that killed 13.",
      why="The first court-martial execution carried out since the Second World War era.",
      src="SCOTUS / Guardian / AP"),
]
ly, lh = 222, 272
for i, L in enumerate(leads):
    x = 24 + i * 332; w = 320
    card(x, ly, w, lh, L["accent"])
    L["art"](x + 10, ly + 12, w - 20, 72)
    d.ellipse([x + 14, ly + 16, x + 38, ly + 40], fill=RED)
    text(x + 26, ly + 20, L["pin"], F("b", 14), (255, 255, 255), "ma")
    chip(x + w - 78, ly + 62, L["chip"], L["accent"])
    yy = para(x + 14, ly + 90, L["head"], F("sb", 20), w - 28, 23, NAVY, 3)
    yy = max(yy, ly + 140)
    yy = para(x + 14, yy + 4, L["body"], F("n", 13), w - 28, 17, INK, 5)
    d.rounded_rectangle([x + 12, ly + lh - 58, x + w - 12, ly + lh - 24], 5, fill=(255, 244, 214))
    text(x + 18, ly + lh - 55, "WHY IT MATTERS", F("b", 9), ORANGE)
    para(x + 18, ly + lh - 44, L["why"], F("n", 10), w - 36, 12, INK, 2)
    text(x + 14, ly + lh - 18, L["src"], F("b", 10), MUT)
    text(x + w - 14, ly + lh - 18, "5 DEC", F("b", 10), RED, "ra")

# ---------- 8 small cards ----------
small = [
 ("4", "plane", NAVY2, "TODAY", "SpiceJet halts scheduled flights for six days",
  "No scheduled services 5-10 Dec as jet-fuel costs bite.", "Airline notice"),
 ("5", "dome", PURPLE, "TODAY", "Doha Forum opens its 24th edition",
  "'Global Trust' theme; Guterres addresses delegates.", "Doha Forum / UN"),
 ("6", "fire", ORANGE, "OFFICIAL", "Sydney under total fire bans in 40C heat",
  "Extreme heat and wind put crews on high alert.", "NSW RFS / BOM"),
 ("7", "storm", TEAL, "OFFICIAL", "Gales and hail lash KwaZulu-Natal",
  "SAWS warns of damaging winds across the province.", "SAWS"),
 ("8", "fuel", RED, "TODAY", "Bolivia diesel-subsidy strike hits day six",
  "Nationwide stoppage over fuel subsidy cuts drags on.", "Local reports"),
 ("9", "flags", GREEN, "TODAY", "Gonzalez and Machado rally at Coromoto",
  "Opposition leaders draw crowds in Venezuela.", "Local reports"),
 ("10", "rome", NAVY, "TODAY", "Meloni gives keynote in Rome at Atreju",
  "Prime minister speaks at 18:00 CET festival close.", "Atreju programme"),
 ("11", "ball", TEAL, "TODAY", "16 sides chase 2027 World Cup places",
  "Deciders include Ukraine-England, Finland-Italy.", "UEFA"),
]
sy, sh, sw = 502, 128, 238
for i, (pin, kind, accent, ch, head, body, src) in enumerate(small):
    x = 24 + (i % 4) * 246; y = sy + (i // 4) * 136
    card(x, y, sw, sh, accent)
    art_strip(x + 8, y + 10, sw - 16, 34, kind, accent)
    d.ellipse([x + sw - 34, y + 14, x + sw - 12, y + 36], fill=RED)
    text(x + sw - 23, y + 17, pin, F("b", 11), (255, 255, 255), "ma")
    yy = para(x + 12, y + 49, head, F("sb", 15), sw - 24, 17, NAVY, 2)
    para(x + 12, max(yy + 3, y + 84), body, F("n", 11), sw - 24, 13, INK, 2)
    text(x + 12, y + sh - 17, src, F("b", 9), MUT)
    chip(x + sw - 66, y + sh - 19, ch, accent)

# ---------- map + also ----------
by, bh = 774, 152
card(24, by, 404, bh, TEAL)
text(36, by + 8, "WHERE IT HAPPENED  -  PINS 1-11", F("b", 11), NAVY)
# stylised continents
mx, my, mw, mh = 36, by + 28, 240, 96
d.rounded_rectangle([mx, my, mx + mw, my + mh], 6, fill=(214, 232, 242))
for pts in [[(18, 22), (62, 12), (78, 30), (58, 52), (34, 48), (20, 38)],      # N America
            [(52, 58), (74, 60), (70, 92), (56, 98), (48, 76)],              # S America
            [(112, 18), (140, 14), (146, 32), (126, 40), (110, 32)],          # Europe
            [(114, 44), (146, 42), (152, 74), (132, 94), (116, 72)],          # Africa
            [(152, 16), (216, 14), (226, 38), (196, 58), (162, 46)],          # Asia
            [(196, 76), (226, 74), (230, 92), (202, 94)]]:                   # Oceania
    d.polygon([(mx + a, my + b) for a, b in pts], fill=(168, 200, 168), outline=(120, 160, 130))
pins = [(1, 108, 58), (2, 152, 22), (3, 46, 36), (4, 184, 50), (5, 160, 46), (6, 218, 86),
        (7, 136, 82), (8, 60, 80), (9, 58, 62), (10, 124, 36), (11, 136, 16)]
for n, px, py in pins:
    d.ellipse([mx + px - 8, my + py - 8, mx + px + 8, my + py + 8], fill=RED, outline=(255, 255, 255), width=1)
    text(mx + px, my + py - 6, str(n), F("b", 9), (255, 255, 255), "ma")
places = ["1 Gambia", "2 Ukraine", "3 Fort Hood", "4 India", "5 Doha", "6 Sydney",
          "7 KwaZulu-Natal", "8 Bolivia", "9 Venezuela", "10 Rome", "11 UEFA Europe"]
for i, p in enumerate(places):
    text(288, by + 28 + i * 11, p, F("n", 10), INK)
text(36, by + bh - 20, "Red pins match the numbered cards above.", F("n", 10), MUT)

card(440, by, 560, bh, PURPLE)
text(452, by + 8, "ALSO ON SATURDAY  -  16 BRIEFS", F("b", 11), NAVY)
also = [
 "Modi and Shah at 61st DGP-IGP meet, Tirupati",
 "Greek PM Mitsotakis in Abu Dhabi",
 "SpaceX Starlink / NROL-132 launch",
 "Abu Dhabi qualifying sets Sunday grid",
 "Tokyo Grand Slam judo opens",
 "Geneva talks resume",
 "Chelsea-Liverpool, 12:30 kick-off",
 "Orlando Pirates in CAF action",
 "NBA Cup quarter-finals",
 "US college title Saturday: Georgia-Texas",
 "Chess: Sindarov leads Gukesh 5.5-3.5",
 "NZ targets Starlink",
 "World Soil Day marked by UN",
 "International Volunteer Day, UN",
 "Hanukkah: first full day, 2nd-night candles",
 "Thailand National Day honours late King",
]
for i, s in enumerate(also):
    cx = 452 + (i // 8) * 280; cy = by + 28 + (i % 8) * 15
    d.ellipse([cx, cy + 4, cx + 6, cy + 10], fill=PURPLE)
    text(cx + 12, cy, s, F("n", 11), INK)

# ---------- footer ----------
fy = 934
d.rectangle([0, fy, W, H], fill=NAVY)
text(24, fy + 8, "DATE CHECK - NOT 5 DEC, LEFT OUT:", F("b", 11), GOLD)
para(24, fy + 26,
     "Cuba leaflets 4 Dec - Billie Holiday pardon 4 Dec - Lebanon grenade 4 Dec - Sarov blast 4 Dec - "
     "India RBI 4 Dec - US payrolls 4 Dec - F-16 Hormuz / Mercosur 4 Dec - Kuno cheetah 4 Dec - "
     "Gaza floods 4 Dec - Estonia border 4 Dec.",
     F("n", 10.5 if False else 11), 640, 14, (220, 228, 242), 3)
text(1000, fy + 8, "LEGEND", F("b", 11), GOLD, "ra")
para(700, fy + 26, "TODAY = happening 5 Dec. OFFICIAL = named authority. Sources on each card; art is diagram, not photo.",
     F("n", 11), 300, 14, (220, 228, 242), 3)
# right-align legend block manually by shifting: redraw cover not needed (left aligned in its column)
# gold rule separating the panels from the date-check footer
d.line([24, 930, 1000, 930], fill=GOLD, width=2)
for tick_x in (24, 512, 1000):
    d.ellipse([tick_x - 3, 927, tick_x + 3, 933], fill=RED)

def main():
    here = Path(__file__).resolve().parent
    out = here / "output"; out.mkdir(exist_ok=True)
    img.save(out / "entry.png", optimize=True)
    img.save(here / "entry.png", optimize=True)
    print(out / "entry.png")

if __name__ == "__main__":
    main()
