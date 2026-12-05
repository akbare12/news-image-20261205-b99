#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 world-news page (1024x1024)."""
import math, os, textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (24, 28, 38); PAPER = (246, 241, 230); NAVY = (13, 24, 43)
RED = (178, 34, 34); GOLD = (201, 148, 42); TEAL = (18, 105, 105)
MUT = (92, 96, 104); CARD = (255, 252, 245); LINE = (205, 196, 176)
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
def F(path, size): return ImageFont.truetype(path, size)
def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def para(d, x, y, text, font, width, fill, leading=None, max_lines=9):
    leading = leading or int(font.size * 1.22)
    for ln in wrap(d, text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill); y += leading
    return y
def pill(d, x, y, text, bg):
    f = F(SANSB, 10); w = int(d.textlength(text, font=f)) + 14
    d.rounded_rectangle([x, y, x + w, y + 17], 8, fill=bg)
    d.text((x + 7, y + 3), text, font=f, fill=(255, 255, 255)); return x + w + 6

img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)
# ---- masthead (dark, serif date) ----
d.rectangle([0, 0, W, 116], fill=NAVY)
d.rectangle([0, 116, W, 121], fill=GOLD)
d.text((28, 14), "THE WORLD IN ONE PAGE  ·  SATURDAY EDITION  ·  ALL TEXT IN ENGLISH",
       font=F(SANSB, 13), fill=(232, 205, 140))
d.text((26, 36), "Saturday 5 December 2026", font=F(SERIF, 52), fill=(250, 246, 235))
d.rounded_rectangle([806, 24, 996, 96], 10, outline=GOLD, width=2)
d.text((826, 34), "30 NUMBERED", font=F(SANSB, 19), fill=(250, 246, 235))
d.text((826, 58), "BRIEFS · 13 PICTURED", font=F(SANSB, 15), fill=(232, 205, 140))
# ---- red ticker ----
d.rectangle([0, 121, W, 149], fill=RED)
d.text((28, 127), "TUNNEL FIRE KILLS 26  •  GAMBIA VOTES WITH MARBLES  •  123 DRONES OVER UKRAINE  •  F-16 DOWN NEAR HORMUZ",
       font=F(SANSB, 15), fill=(255, 255, 255))
# ---- KPI strip (shuffled order) ----
kpis = [("26", "dead, Fujian tunnel"), ("1.15M", "Gambia voters"),
        ("123", "drones, Kyiv/Kaniv"), ("4", "killed in barrage"),
        ("1961", "last US military\nexecution"), ("5 + ~30", "Reko Diq dead/hostages"),
        ("3rd", "night over Riyadh")]
x = 16
for i, (num, lab) in enumerate(kpis):
    w = 138 if i < 6 else 140
    d.rounded_rectangle([x, 157, x + w, 205], 8, fill=CARD, outline=LINE, width=1)
    d.rectangle([x, 157, x + w, 162], fill=[RED, TEAL, NAVY, GOLD][i % 4])
    d.text((x + 10, 164), num, font=F(SERIF, 24), fill=INK)
    para(d, x + 10, 192, lab.replace("\n", " "), F(SANS, 10), w - 16, MUT, 11, 1)
    x += w + 6

# ---- mini scene painter: distinct pictogram per story ----
def scene(box, kind, c1, c2):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    for i in range(h):
        t = i / max(h - 1, 1)
        d.line([x0, y0 + i, x1, y0 + i],
               fill=tuple(int(c1[j] + (c2[j] - c1[j]) * t) for j in range(3)))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2; s = min(w, h)
    if kind == "fire":  # tunnel arch + flames
        d.pieslice([cx - s//2, cy - s//2, cx + s//2, cy + s//2], 180, 360, fill=(40, 40, 48))
        d.rectangle([cx - s//2, cy, cx + s//2, y1], fill=(40, 40, 48))
        for k, fx in enumerate(range(cx - s//3, cx + s//3, max(s//6, 8))):
            fh = s // 3 + (k % 3) * s // 9
            d.polygon([(fx, y1 - 4), (fx + s//10, y1 - fh), (fx + s//5, y1 - 4)],
                      fill=[(240, 120, 30), (250, 180, 40), (215, 60, 25)][k % 3])
    elif kind == "vote":  # ballot drum + marbles
        d.rounded_rectangle([cx - s//3, cy - s//4, cx + s//3, y1 - 8], 8, fill=(245, 240, 225))
        d.rectangle([cx - s//3, cy - s//4, cx + s//3, cy - s//4 + 12], fill=TEAL)
        for i, (mx, my) in enumerate([(-.18, .12), (0, .2), (.18, .1), (-.09, .3), (.1, .3)]):
            r = max(s // 11, 5)
            d.ellipse([cx + mx*s - r, cy + my*s - r, cx + mx*s + r, cy + my*s + r],
                      fill=[RED, GOLD, TEAL, NAVY, (120, 60, 140)][i])
        d.ellipse([cx - 9, y0 + 8, cx + 9, y0 + 26], fill=GOLD)
    elif kind == "drone":
        for i, (dx, dy) in enumerate([(-.3, -.2), (0, -.32), (.3, -.18), (-.15, .05), (.18, .08)]):
            px, py = cx + dx * w, cy + dy * h
            d.line([px - 16, py, px + 16, py], fill=(235, 235, 240), width=3)
            d.ellipse([px - 6, py - 5, px + 6, py + 5], fill=(235, 235, 240))
            d.line([px, py + 5, px - 8, py + 20], fill=(250, 190, 60), width=2)
        for bx in range(x0 + 14, x1 - 10, 34):
            bh = 16 + (bx * 7) % 26
            d.rectangle([bx, y1 - bh, bx + 24, y1], fill=(22, 26, 40))
    elif kind == "clock":
        r = s // 3; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(248, 244, 232), outline=INK, width=4)
        d.line([cx, cy, cx, cy - r + 10], fill=RED, width=5)
        d.line([cx, cy, cx + r - 14, cy + 8], fill=INK, width=5)
        d.rectangle([x0 + 12, y1 - 16, x1 - 12, y1 - 8], fill=(60, 60, 70))
    elif kind == "shield":
        d.polygon([(cx, y0 + 8), (cx + s//3, y0 + 20), (cx + s//3, cy + 8),
                   (cx, y1 - 8), (cx - s//3, cy + 8), (cx - s//3, y0 + 20)], fill=(235, 238, 245))
        d.line([x0 + 16, y0 + 14, cx - 8, cy], fill=(250, 190, 60), width=4)
        for a in range(0, 360, 45):
            d.line([cx - 8, cy, cx - 8 + 20 * math.cos(math.radians(a)),
                    cy + 20 * math.sin(math.radians(a))], fill=(240, 120, 30), width=3)
    elif kind == "ship":
        d.polygon([(cx - s//2, cy + 8), (cx + s//2, cy + 8), (cx + s//3, y1 - 10),
                   (cx - s//3, y1 - 10)], fill=(35, 45, 65))
        d.rectangle([cx - s//4, cy - 16, cx + s//5, cy + 8], fill=(220, 90, 40))
        d.rectangle([cx + s//6, cy - 34, cx + s//6 + 10, cy - 14], fill=(240, 240, 240))
        for wy in (y1 - 8, y1 - 3):
            d.line([x0 + 8, wy, x1 - 8, wy], fill=(140, 200, 225), width=3)
    elif kind == "jet":
        d.polygon([(x0 + 16, cy + 16), (cx + 10, cy - 6), (x1 - 18, cy - 22),
                   (cx + 22, cy + 8), (cx + 40, cy + 26), (cx + 6, cy + 20)], fill=(238, 240, 245))
        d.pieslice([cx - 34, y0 + 4, cx + 2, y0 + 40], 180, 360, fill=(250, 190, 60))
        d.line([cx - 16, y0 + 22, cx - 16, cy + 18], fill=(255, 255, 255), width=2)
    elif kind == "mine":
        d.polygon([(x0 + 8, y1), (cx - 20, y0 + 14), (cx + 30, y1)], fill=(105, 80, 60))
        d.polygon([(cx - 6, y1), (cx + 44, y0 + 30), (x1 - 8, y1)], fill=(80, 62, 48))
        d.pieslice([cx - 26, cy + 6, cx + 26, y1 + 18], 180, 360, fill=(25, 22, 20))
        d.ellipse([x1 - 42, y0 + 8, x1 - 18, y0 + 32], fill=(250, 205, 90))
    elif kind == "power":
        for px in (cx - s//3, cx + s//3):
            d.line([px, y1, px, y0 + 16], fill=(30, 34, 44), width=5)
            d.line([px - 22, y0 + 22, px + 22, y0 + 22], fill=(30, 34, 44), width=4)
        d.line([cx - s//3 - 22, y0 + 22, cx + s//3 + 22, y0 + 30], fill=(30, 34, 44), width=2)
        d.polygon([(cx + 6, cy - 6), (cx - 10, cy + 22), (cx + 2, cy + 22),
                   (cx - 6, y1 - 6), (cx + 16, cy + 12), (cx + 4, cy + 12)], fill=(120, 120, 130))
    elif kind == "forum":
        d.polygon([(cx, y0 + 4), (x1 - 20, y0 + h // 3), (x0 + 20, y0 + h // 3)], fill=(245, 240, 225))
        for px in range(x0 + 30, x1 - 24, max(w // 6, 18)):
            d.rectangle([px, y0 + h // 3 + 3, px + 10, y1 - 8], fill=(245, 240, 225))
        d.rectangle([x0 + 16, y1 - 8, x1 - 16, y1 - 3], fill=(245, 240, 225))
    elif kind == "tanker":
        d.polygon([(x0 + 12, cy + 12), (x1 - 12, cy + 12), (x1 - 34, y1 - 12),
                   (x0 + 34, y1 - 12)], fill=(30, 40, 58))
        for px in range(x0 + 34, x1 - 50, 30):
            d.ellipse([px, cy - 8, px + 26, cy + 14], fill=(200, 70, 40))
        d.polygon([(cx, cy - 34), (cx + 12, cy - 6), (cx - 12, cy - 6)], fill=(250, 170, 50))
    elif kind == "atom":
        for a in (0, 60, 120):
            d.ellipse([cx - s//3, cy - s//7, cx + s//3, cy + s//7], outline=(240, 240, 245), width=3)
            # rotated rings approximated by arcs offset
            d.arc([cx - s//7, cy - s//3, cx + s//7, cy + s//3], a, a + 300, fill=(240, 240, 245), width=3)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(250, 205, 90))
    elif kind == "coin":
        r = s // 3; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(242, 169, 0), outline=(180, 120, 0), width=4)
        bf = F(SANSB, max(int(r * 1.5), 12))
        d.text((cx - d.textlength("B", font=bf) / 2, cy - bf.size * 0.62), "B", font=bf, fill=(255, 255, 255))
        d.line([x0 + 14, y0 + 16, cx - r - 6, cy - 8, x1 - 16, cy + 22], fill=RED, width=4)

heroes = [
 (1, "CHINA · DISASTER", "Tunnel truck fire kills 26 in Fujian",
  "A truck fire in a Fujian tunnel killed 26, the day's deadliest incident.",
  "WHY: tunnel safety and freight risk in focus.", "fire",
  (70, 30, 25), (150, 60, 35), "CONFIRMED", RED),
 (2, "WEST AFRICA · ELECTION", "Gambia votes: Barrow seeks a third term",
  "1.15M voters, 7 candidates, marbles dropped into drums.",
  "WHY: a rare marble vote tests a young democracy.", "vote",
  (20, 80, 90), (60, 140, 120), "CONFIRMED", TEAL),
 (3, "EUROPE · WAR", "123 drones, 25 cruise missiles over Ukraine",
  "Barrage hit Kyiv and Kaniv overnight; 4 killed. Dam claim unverified.",
  "WHY: air defence and the grid under strain.", "drone",
  (25, 35, 70), (70, 90, 140), "CONFIRMED", NAVY),
]
hx = 16
for num, kick, head, deck, why, kind, c1, c2, status, accent in heroes:
    w = 324
    d.rounded_rectangle([hx, 213, hx + w, 438], 10, fill=CARD, outline=LINE, width=1)
    scene((hx + 8, 221, hx + w - 8, 322), kind, c1, c2)
    d.ellipse([hx + 14, 227, hx + 46, 259], fill=accent)
    d.text((hx + 22 if num < 10 else hx + 18, 233), str(num), font=F(SANSB, 17), fill=(255, 255, 255))
    kw = int(d.textlength(kick, font=F(SANSB, 11))) + 16
    d.rounded_rectangle([hx + 52, 230, hx + 52 + kw, 250], 6, fill=(250, 246, 235))
    d.text((hx + 60, 234), kick, font=F(SANSB, 11), fill=accent)
    y = para(d, hx + 14, 328, head, F(SERIF, 21), w - 28, INK, 24, 2)
    y = para(d, hx + 14, y + 2, deck, F(SANS, 12), w - 28, (55, 58, 66), 15, 2)
    para(d, hx + 14, 414, why, F(SANSB, 10), w - 28, accent, 12, 1)
    pill(d, hx + w - 108, 232, status, accent)
    hx += w + 10

cards = [
 (4, "USA · MILITARY", "Fort Hood execution set for 1pm CST",
  "Hasan firing squad scheduled; first US military execution since 1961. Not yet carried out.", "clock", (90, 80, 60), (150, 130, 95), "CONFIRMED"),
 (5, "SAUDI · AIR DEFENCE", "Houthi missile downed over Riyadh",
  "Intercepted for a 3rd night over the capital.", "shield", (30, 50, 90), (80, 120, 170), "REPORTED"),
 (6, "SAUDI · RED SEA", "Farasan pier hit, limited damage",
  "Strike reported at the island pier; damage called limited.", "ship", (25, 80, 110), (90, 160, 190), "REPORTED"),
 (7, "HORMUZ · AVIATION", "US F-16 down off Oman; pilot rescued",
  "Pilot ejected and was recovered by drone boat. Cause disputed: see brief 18.", "jet", (60, 70, 110), (130, 150, 200), "CLAIM"),
 (8, "PAKISTAN · MINING", "Reko Diq attack: 5 dead, hostages held",
  "About 24-30 hostages incl. foreigners; 950+ people secured.", "mine", (110, 80, 50), (175, 135, 85), "REPORTED"),
 (9, "UKRAINE · ENERGY", "All-day power cuts after grid strikes",
  "Outages stretched across the day after strikes on the grid.", "power", (70, 70, 85), (140, 140, 155), "CONFIRMED"),
 (10, "QATAR · DIPLOMACY", "Doha Forum opens amid Iran/US stalemate",
  "Araghchi among speakers as talks stay deadlocked.", "forum", (110, 45, 70), (175, 95, 120), "REPORTED"),
 (11, "UAE · SHIPPING", "Tankers hit and ablaze off Fujairah",
  "Fires reported on tankers near the Strait of Hormuz.", "tanker", (35, 60, 90), (100, 140, 175), "REPORTED"),
 (12, "RUSSIA · NUCLEAR TOWN", "Sarov explosion kills 5",
  "Radiation reported normal after the blast in the closed town.", "atom", (55, 45, 95), (115, 95, 165), "REPORTED"),
 (13, "GLOBAL · MARKETS", "Bitcoin slips below $50k",
  "Traded roughly $41-45k intraday amid quantum/AI encryption fears.", "coin", (45, 45, 60), (95, 95, 115), "REPORTED"),
]
for i, (num, kick, head, deck, kind, c1, c2, status) in enumerate(cards):
    col, row = i % 5, i // 5
    x0, y0, w, h = 16 + col * 200, 446 + row * 138, 192, 130
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 8, fill=CARD, outline=LINE, width=1)
    scene((x0 + 6, y0 + 6, x0 + w - 6, y0 + 52), kind, c1, c2)
    d.ellipse([x0 + 9, y0 + 9, x0 + 33, y0 + 33], fill=NAVY)
    d.text((x0 + 16 if num < 10 else x0 + 12, y0 + 13), str(num), font=F(SANSB, 13), fill=(255, 255, 255))
    kw = int(d.textlength(kick, font=F(SANSB, 9))) + 12
    d.rounded_rectangle([x0 + 36, y0 + 10, x0 + 36 + kw, y0 + 27], 5, fill=(250, 246, 235))
    d.text((x0 + 42, y0 + 13), kick, font=F(SANSB, 9), fill=NAVY)
    pill(d, x0 + w - 86, y0 + 31, status, TEAL if status == "CONFIRMED" else (150, 105, 20) if status == "REPORTED" else RED)
    y = para(d, x0 + 9, y0 + 56, head, F(SANSB, 13), w - 18, INK, 15, 2)
    para(d, x0 + 9, y + 1, deck, F(SANS, 10), w - 18, (60, 63, 72), 12, 3)

# ---- bottom: world map (left) + ALSO briefs (right, dark) ----
d.rounded_rectangle([16, 730, 452, 946], 10, fill=(226, 236, 242), outline=LINE, width=1)
d.text((28, 738), "WHERE IT HAPPENED — pins match story numbers", font=F(SANSB, 11), fill=NAVY)
mx0, my0, mx1, my1 = 28, 760, 440, 934
land = [(0.03,0.30,0.24,0.62),(0.16,0.62,0.27,0.92),(0.44,0.26,0.58,0.44),
        (0.45,0.44,0.60,0.80),(0.56,0.20,0.86,0.52),(0.78,0.62,0.94,0.84),
        (0.30,0.18,0.44,0.34)]
for a, b, c, e in land:
    d.rounded_rectangle([mx0 + a*(mx1-mx0), my0 + b*(my1-my0),
                         mx0 + c*(mx1-mx0), my0 + e*(my1-my0)], 18, fill=(168, 190, 150))
pins = [(1, .82, .44), (2, .43, .55), (3, .55, .27), (4, .16, .42), (5, .60, .50),
        (6, .56, .58), (7, .68, .40), (8, .73, .38), (9, .59, .33), (10, .65, .51),
        (11, .70, .48), (12, .64, .22), (13, .34, .22)]
for num, px, py in pins:
    cx, cy = mx0 + px*(mx1-mx0), my0 + py*(my1-my0)
    d.ellipse([cx-10, cy-10, cx+10, cy+10], fill=RED, outline=(255,255,255), width=2)
    d.text((cx-4 if num < 10 else cx-7, cy-6), str(num), font=F(SANSB, 10), fill=(255,255,255))

d.rounded_rectangle([462, 730, 1008, 946], 10, fill=NAVY)
d.text((478, 738), "ALSO TODAY — briefs 14-30", font=F(SANSB, 13), fill=(232, 205, 140))
also = [
 "14 Kaniv dam hit: CLAIM; traffic closed",
 "15 Waltz named White House press sec. (REP.)",
 "16 Hezbollah's Qassem: protest campaign (REP.)",
 "17 Artex hack blamed on China; Beijing denies",
 "18 Hormuz cause: Iran friendly-fire vs US SAM",
 "19 Fort Hood 2009: Hasan killed 13 (context)",
 "20 Reko Diq: foreigners among the hostages",
 "21 Reko Diq: 950+ people secured at the mine",
 "22 Bitcoin range labelled intraday, not a close",
 "23 Quantum/AI fears cited for crypto sell-off",
 "24 Gambia: marbles, not paper ballots",
 "25 Gambia: 7 candidates on the ballot",
 "26 Kyiv + Kaniv both under the barrage",
 "27 25 cruise missiles alongside 123 drones",
 "28 Riyadh: interception a 3rd straight night",
 "29 Sarov: radiation readings reported normal",
 "30 Doha: stalemate, no breakthrough signalled",
]
for i, line in enumerate(also):
    col, row = i % 2, i // 2
    para(d, 478 + col * 272, 762 + row * 20, line, F(SANS, 11), 262, (240, 238, 230), 13, 1)

# ---- footer: date check + sources ----
d.rectangle([0, 954, W, H], fill=(238, 231, 214))
d.line([0, 954, W, 954], fill=GOLD, width=3)
para(d, 28, 960, "DATE CHECK: Bolton 6 months, US jobs -6,000 and Tunisia 23 dead are 4 Dec finals — kept out of the 5 Dec leads. "
     "Hormuz cause and the Kaniv dam remain CLAIM, not settled fact; Fort Hood is scheduled, not yet carried out.",
     F(SANSB, 11), 700, INK, 14, 3)
para(d, 742, 960, "Sources: wire + aggregator cross-check. Labels: CONFIRMED / REPORTED / CLAIM.",
     F(SANS, 10), 254, MUT, 13, 3)
d.text((28, 1002), "Saturday 5 December 2026 · 30 numbered briefs · 13 pictured · pins match numbers",
       font=F(SANSB, 10), fill=MUT)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out))
