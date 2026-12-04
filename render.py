#!/usr/bin/env python3
"""Render 'THE WORLD DISPATCH' — a one-image summary of 3 December 2026 world news.

Drawn programmatically with PIL at 2x and downsampled to 1024x1024.
Deterministic: fixed layout, fixed text, no randomness, no network.
Design: warm broadsheet (off-white paper, charcoal ink, one crimson accent).
Copy: headlines/standfirsts drafted with Gemini from a cross-verified news digest.
"""
from PIL import Image, ImageDraw, ImageFont
import os

S = 2  # supersample factor
W = 1024 * S

PAPER = (247, 244, 236)      # #F7F4EC
PANEL = (237, 232, 220)      # #EDE8DC
INK = (20, 20, 20)           # #141414
BODY = (58, 56, 52)          # #3A3834
META = (110, 105, 95)        # #6E695F
HAIR = (206, 199, 185)       # #CEC7B9
ACCENT = (184, 29, 36)       # #B81D24
LAND = (219, 212, 197)       # #DBD4C5
LAND_EDGE = (190, 182, 164)  # #BEB6A4
TRACK = (221, 214, 199)      # #DDD6C7

FD = "/usr/share/fonts/truetype/liberation/"
SERIF_B = FD + "LiberationSerif-Bold.ttf"
SERIF_I = FD + "LiberationSerif-Italic.ttf"
SANS_B = FD + "LiberationSans-Bold.ttf"
SANS = FD + "LiberationSans-Regular.ttf"

img = Image.new("RGB", (W, W), PAPER)
d = ImageDraw.Draw(img)


def F(path, px):
    return ImageFont.truetype(path, int(px * S))


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor)


def tw(s, font):
    return d.textlength(s, font=font) / S


def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(x, y, s, font, maxw, lh, fill=BODY):
    for ln in wrap(s, font, maxw):
        text(x, y, ln, font, fill)
        y += lh
    return y


def hline(x0, x1, y, wpx, fill=INK):
    d.line([(x0 * S, y * S), (x1 * S, y * S)], fill=fill, width=max(1, int(wpx * S)))


def chip(x, y, n, r=10):
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=ACCENT)
    text(x, y + 0.5, str(n), F(SANS_B, 11.5), fill=(255, 255, 255), anchor="mm")


def kicker(x, y, n, label):
    chip(x + 10, y + 7, n)
    text(x + 28, y, label, F(SANS_B, 11.5), fill=INK)
    return y + 22


# ---------------------------------------------------------------- masthead
MX0, MX1 = 32, 992

mh = F(SERIF_B, 55)
title = "THE WORLD DISPATCH"
while tw(title, mh) > 880:
    mh = F(SERIF_B, mh.size / S - 2)
text(512, 20, title, mh, fill=INK, anchor="ma")

meta_f = F(SANS, 12)
meta_b = F(SANS_B, 12)
text(MX0, 84, "VOL. I · No. 337", meta_f, fill=META)
text(512, 84, "THURSDAY, 3 DECEMBER 2026", meta_b, fill=INK, anchor="ma")
rgt = "GLOBAL EDITION"
text(MX1 - tw(rgt, meta_f), 84, rgt, meta_f, fill=META)
hline(MX0, MX1, 104, 2.6)
hline(MX0, MX1, 109, 1.0)

# masthead ears (classic broadsheet boxes flanking the title)
for ex in (MX0, MX1 - 158):
    d.rectangle([ex * S, 22 * S, (ex + 158) * S, 70 * S], outline=HAIR, width=S)
hline(MX1 - 158, MX1, 22, 2.2, fill=ACCENT)
text(MX0 + 10, 29, "TODAY'S EDITION", F(SANS_B, 10.5), fill=INK)
text(MX0 + 10, 46, "6 stories · 4 briefs", F(SANS, 10.5), fill=BODY)
text(MX1 - 148, 29, "CLIMATE RECORD", F(SANS_B, 10.5), fill=INK)
text(MX1 - 148, 46, "Nov +2.05°C · Record El Niño", F(SANS, 10.5), fill=BODY)

# ---------------------------------------------------------------- zone 2: lead + map
Z2Y = 120
lx, lw = MX0, 560
y = kicker(lx, Z2Y, 1, "EUROPE · UKRAINE")
y = para(lx, y + 2, "Russian Strikes Hit Kyiv for Third Day, Damaging German Embassy",
         F(SERIF_B, 35), lw, 40, fill=INK)
y = para(lx, y + 6,
         "At least 4 were killed at an Obolon shopping centre and ~24 died across "
         "Ukraine as Berlin summoned Russia's envoy over Putin's \u201cduplicity.\u201d",
         F(SANS, 14.5), lw, 20.5)
sy = y + 10
hline(lx, lx + lw, sy, 1.1, fill=HAIR)
stats = ["3RD STRAIGHT DAY", "~24 KILLED NATIONWIDE", "GERMAN EMBASSY DAMAGED"]
sf = F(SANS_B, 12)
colw = lw / 3
for i, s_ in enumerate(stats):
    cx = lx + colw * i + (16 if i else 0)
    if i:
        d.line([((lx + colw * i) * S, (sy + 4) * S), ((lx + colw * i) * S, (sy + 26) * S)],
               fill=HAIR, width=S)
    text(cx, sy + 7, s_, sf, fill=ACCENT if i == 0 else INK)
hline(lx, lx + lw, sy + 32, 1.1, fill=HAIR)
by = para(lx, sy + 42,
     "Mayor Vitali Klitschko confirmed the Obolon toll on Thursday morning; in "
     "Kharkiv, a strike injured nine. President Zelenskyy appealed for F-16 "
     "ammunition and faster interceptor production.",
     F(SANS, 13.5), lw, 19.5)
# pull-quote box filling the space under the lead
qb = by + 6
d.rectangle([lx * S, qb * S, (lx + lw) * S, (qb + 54) * S], fill=PANEL)
d.rectangle([lx * S, qb * S, (lx + 4) * S, (qb + 54) * S], fill=ACCENT)
text(lx + 16, qb + 8, "DIPLOMATIC FALLOUT", F(SANS_B, 10.5), fill=ACCENT)
para(lx + 16, qb + 25,
     "Berlin summons Russian envoy, accusing Putin of \u201cduplicity\u201d after "
     "strikes damaged the German embassy.",
     F(SERIF_I, 13.5), lw - 30, 17, fill=INK)

# ---------------------------------------------------------------- world map
mapx0, mapy0, mapx1, mapy1 = 616, Z2Y, 992, 452
d.rectangle([mapx0 * S, mapy0 * S, mapx1 * S, mapy1 * S], fill=(230, 223, 209), outline=HAIR, width=S)
d.rectangle([(mapx0 + 4) * S, (mapy0 + 4) * S, (mapx1 - 4) * S, (mapy1 - 4) * S], outline=HAIR, width=S)
text(mapx0 + 12, mapy0 + 9, "WORLD DATELINE MAP", F(SANS_B, 11.5), fill=INK)
text(mapx1 - 12, mapy0 + 9, "3 DEC 2026", F(SANS, 11.5), fill=META, anchor="ra")

gx0, gy0, gx1, gy1 = mapx0 + 10, mapy0 + 34, mapx1 - 10, mapy1 - 26


def proj(lon, lat):
    return (gx0 + (lon + 180) / 360 * (gx1 - gx0),
            gy0 + (85 - lat) / 145 * (gy1 - gy0))


for lon in range(-120, 180, 60):
    x, _ = proj(lon, 0)
    d.line([(x * S, gy0 * S), (x * S, gy1 * S)], fill=(226, 220, 204), width=S)
for lat in range(-30, 90, 30):
    _, y = proj(0, lat)
    d.line([(gx0 * S, y * S), (gx1 * S, y * S)], fill=(226, 220, 204), width=S)

NA = [(-168, 65), (-158, 71), (-140, 70), (-128, 70), (-117, 69), (-105, 68), (-95, 69),
      (-90, 69), (-85, 66), (-82, 62), (-78, 58), (-72, 58), (-68, 55), (-64, 52),
      (-66, 48), (-70, 44), (-71, 41), (-74, 39), (-75, 35), (-76, 32), (-80, 31),
      (-81, 26), (-80, 22), (-83, 21), (-87, 21), (-90, 20), (-94, 18), (-97, 16),
      (-94, 17), (-90, 14), (-86, 13), (-83, 10), (-79, 9), (-81, 12), (-84, 15),
      (-88, 16), (-92, 15), (-97, 16), (-102, 18), (-105, 20), (-108, 23), (-110, 24),
      (-113, 28), (-117, 33), (-122, 37), (-124, 42), (-124, 47), (-130, 54),
      (-140, 60), (-152, 60), (-162, 61)]
SA = [(-79, 9), (-75, 11), (-71, 12), (-64, 11), (-59, 8), (-54, 6), (-51, 4), (-50, 0),
      (-44, -3), (-38, -5), (-39, -9), (-40, -13), (-40, -17), (-41, -22), (-48, -26),
      (-52, -32), (-54, -36), (-58, -39), (-62, -41), (-65, -45), (-67, -49), (-68, -52),
      (-68, -55), (-70, -54), (-72, -52), (-73, -47), (-73, -42), (-73, -37), (-72, -31),
      (-70, -24), (-70, -19), (-72, -16), (-75, -15), (-77, -11), (-79, -7), (-80, -4),
      (-78, 0), (-77, 3), (-78, 6)]
AF = [(-6, 35), (-2, 35), (3, 37), (9, 37), (11, 34), (15, 32), (20, 32), (25, 32),
      (30, 31), (32, 31), (34, 28), (35, 24), (37, 22), (39, 20), (40, 15), (42, 12),
      (44, 11), (48, 11), (51, 12), (50, 15), (48, 10), (46, 5), (42, 0), (41, -5),
      (40, -10), (39, -15), (37, -19), (35, -23), (33, -27), (31, -30), (27, -33),
      (21, -34), (18, -33), (16, -29), (14, -23), (13, -18), (12, -13), (12, -6),
      (10, -1), (9, 4), (6, 4), (2, 6), (-3, 5), (-8, 5), (-12, 8), (-15, 11),
      (-17, 14), (-17, 17), (-16, 21), (-16, 24), (-15, 27), (-13, 29), (-10, 31),
      (-8, 33)]
EU = [(-9, 43), (-9, 37), (-6, 36), (-2, 36), (0, 38), (3, 39), (3, 42), (7, 43),
      (8, 44), (10, 44), (12, 44), (14, 42), (13, 40), (16, 38), (18, 40), (19, 42),
      (15, 44), (13, 45), (18, 46), (23, 40), (24, 38), (26, 38), (27, 36), (30, 36),
      (33, 36), (36, 36), (36, 34), (34, 31), (34, 28), (35, 23), (39, 20), (42, 15),
      (45, 12), (52, 15), (55, 17), (59, 20), (59, 22), (57, 24), (53, 26), (51, 29),
      (49, 30), (50, 25), (56, 25), (61, 25), (66, 25), (68, 23), (70, 21), (72, 19),
      (73, 16), (74, 13), (76, 10), (77, 8), (79, 10), (80, 13), (80, 16), (83, 18),
      (86, 20), (89, 22), (92, 21), (94, 17), (97, 15), (99, 9), (101, 4), (104, 1),
      (104, 6), (102, 9), (100, 13), (99, 17), (101, 20), (105, 20), (108, 15),
      (109, 12), (110, 10), (108, 12), (107, 16), (109, 19), (110, 20), (112, 21),
      (115, 22), (118, 24), (120, 26), (121, 28), (122, 30), (121, 32), (120, 34),
      (119, 35), (120, 37), (122, 38), (124, 40), (126, 41), (128, 40), (130, 42),
      (132, 43), (135, 44), (138, 46), (140, 48), (142, 50), (141, 53), (140, 56),
      (142, 59), (145, 60), (150, 60), (155, 62), (158, 65), (162, 66), (166, 65),
      (170, 66), (175, 65), (178, 65), (178, 68), (170, 69), (160, 69), (150, 70),
      (140, 72), (130, 71), (120, 72), (110, 73), (100, 76), (90, 74), (80, 73),
      (70, 72), (60, 69), (50, 68), (40, 67), (35, 65), (33, 66), (30, 70), (25, 71),
      (20, 70), (18, 69), (14, 67), (12, 65), (10, 62), (8, 60), (5, 60), (5, 58),
      (7, 57), (8, 55), (6, 53), (3, 51), (0, 49), (-2, 48), (-4, 48), (-2, 46),
      (-2, 44), (-5, 43)]
AU = [(113, -22), (112, -26), (114, -31), (115, -34), (117, -35), (121, -34), (124, -33),
      (129, -32), (132, -32), (134, -33), (135, -35), (137, -35), (138, -36), (139, -37),
      (141, -38), (144, -38), (146, -38), (148, -37), (150, -37), (151, -35), (152, -32),
      (153, -29), (153, -26), (152, -23), (150, -22), (147, -19), (145, -16), (143, -14),
      (142, -11), (141, -13), (141, -16), (140, -18), (139, -17), (136, -15), (136, -12),
      (134, -12), (132, -11), (130, -12), (128, -14), (126, -14), (124, -16), (122, -17),
      (120, -19), (118, -20), (116, -21)]
UK = [(-5, 50), (-3, 50), (-1, 51), (0, 52), (1, 52), (0, 54), (-1, 56), (-2, 58),
      (-4, 58), (-6, 57), (-5, 55), (-6, 53), (-5, 52), (-4, 51)]
JP = [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 36), (141, 38),
      (141, 40), (141, 42), (142, 44), (143, 43), (142, 41), (141, 39), (140, 37),
      (139, 35), (137, 34), (135, 34), (133, 33), (131, 32)]
SUMATRA = [(95, 5), (99, 2), (102, -1), (104, -3), (105, -5), (103, -4), (100, 0), (97, 3)]
BORNEO = [(109, 1), (112, 3), (115, 4), (117, 5), (119, 2), (118, -1), (116, -3),
          (113, -3), (110, -2)]
JAVA = [(106, -6), (109, -7), (112, -7), (114, -8), (113, -9), (109, -8), (106, -7)]
NG = [(136, -2), (141, -3), (146, -6), (149, -9), (147, -8), (142, -5), (138, -3)]

for poly in (NA, SA, AF, EU, AU, UK, JP, SUMATRA, BORNEO, JAVA, NG):
    pts = [(x * S, y * S) for x, y in (proj(lon, lat) for lon, lat in poly)]
    d.polygon(pts, fill=LAND, outline=LAND_EDGE, width=S)

# ocean labels
oc = F(SERIF_I, 10.5)
for lon, lat, s_ in [(-38, 28, "ATLANTIC"), (-152, 28, "PACIFIC"), (78, -18, "INDIAN")]:
    px, py = proj(lon, lat)
    text(px, py, s_, oc, fill=(168, 160, 144), anchor="mm")

# pins with place labels: (n, lon, lat, label, label side)
PINS = [(1, 30.5, 50.4, "KYIV", "r"), (2, 56.3, 26.6, "HORMUZ", "b"),
        (3, -77.0, 38.9, "WASHINGTON", "l"), (4, -150.0, 0.0, "EL NIÑO", "b"),
        (5, 84.1, 28.4, "NEPAL", "r"), (6, 34.9, 31.0, "ISRAEL", "l")]
lf = F(SANS_B, 9.5)
for n, lon, lat, lab, side in PINS:
    px, py = proj(lon, lat)
    chip(px, py, n, r=9)
    if side == "r":
        text(px + 13, py - 5, lab, lf, fill=INK)
    elif side == "l":
        text(px - 13 - tw(lab, lf), py - 5, lab, lf, fill=INK)
    else:
        text(px, py + 13, lab, lf, fill=INK, anchor="ma")

text(mapx0 + 12, mapy1 - 20, "NUMBERED PINS MATCH THE STORIES", F(SANS, 10.5), fill=META)

# ---------------------------------------------------------------- zone 3: middle deck
Z3Y = 476
hline(MX0, MX1, Z3Y - 12, 1.1, fill=HAIR)
for vx in (348, 676):
    d.line([(vx * S, (Z3Y + 2) * S), (vx * S, 752 * S)], fill=HAIR, width=S)

# col 1 — Hormuz
x, w = 32, 304
y = kicker(x, Z3Y, 2, "MIDDLE EAST · HORMUZ")
y = para(x, y + 2, "Tanker Explodes After Hitting Mine Leaving Strait of Hormuz",
         F(SERIF_B, 21.5), w, 26, fill=INK)
para(x, y + 7,
     "Iran's IRGC said the vessel caught fire on the southern route under US "
     "air cover as the blockade holds. Tehran also claimed hits on US drones "
     "over the strait.",
     F(SANS, 14), w, 20)
# strait status micro-panel
py0 = 696
d.rectangle([x * S, py0 * S, (x + w) * S, (py0 + 50) * S], fill=PANEL, outline=HAIR, width=S)
text(x + 10, py0 + 7, "STRAIT STATUS", F(SANS_B, 10), fill=META)
d.ellipse([(x + 10) * S, (py0 + 27) * S, (x + 18) * S, (py0 + 35) * S], fill=ACCENT)
text(x + 24, py0 + 24, "MINE BLAST · SOUTHERN ROUTE", F(SANS_B, 10.5), fill=INK)
text(x + 24, py0 + 37, "US BLOCKADE ACTIVE", F(SANS, 10.5), fill=BODY)

# col 2 — Nvidia
x, w = 360, 304
y = kicker(x, Z3Y, 3, "US–CHINA · TECH")
y = para(x, y + 2, "Nvidia Chief Admits Chip Smuggling in Senate Grilling",
         F(SERIF_B, 21.5), w, 26, fill=INK)
para(x, y + 7,
     "CEO Jensen Huang told the Senate Banking Committee some chips were "
     "smuggled to China, clashing with general counsel Tim Teter's testimony.",
     F(SANS, 14), w, 20)
# testimony clash micro-panel
py0 = 696
d.rectangle([x * S, py0 * S, (x + w) * S, (py0 + 50) * S], fill=PANEL, outline=HAIR, width=S)
text(x + 10, py0 + 7, "TESTIMONY CLASH", F(SANS_B, 10), fill=META)
text(x + 10, py0 + 24, "HUANG, CEO", F(SANS_B, 10.5), fill=INK)
text(x + 96, py0 + 24, "— admitted chips reached China", F(SANS, 10.5), fill=BODY)
text(x + 10, py0 + 37, "TETER, COUNSEL", F(SANS_B, 10.5), fill=INK)
text(x + 118, py0 + 37, "— contradicted him · 12-hr session", F(SANS, 10.5), fill=BODY)

# col 3 — Climate + gauge
x, w = 688, 304
y = kicker(x, Z3Y, 4, "GLOBAL · CLIMATE")
y = para(x, y + 2, "Record El Niño to Last Into 2027 After +2.05°C November",
         F(SERIF_B, 21.5), w, 26, fill=INK)
y = para(x, y + 7,
         "WMO warns the strongest El Niño since 1950 will peak around Dec–Jan. "
         "The chance of it lasting through March 2027 is near 100%.",
         F(SANS, 14), w, 20)
gy = y + 12
text(x, gy, "NOVEMBER GLOBAL TEMPERATURE", F(SANS_B, 10.5), fill=META)
gy += 18
track_w = 196
d.rectangle([x * S, gy * S, (x + track_w) * S, (gy + 13) * S], fill=TRACK)
fill_w = track_w * (2.05 / 2.5)
d.rectangle([x * S, gy * S, (x + fill_w) * S, (gy + 13) * S], fill=ACCENT)
tick_x = x + track_w * (1.5 / 2.5)
for yy in range(0, 14, 4):
    d.line([(tick_x * S, (gy + yy) * S), (tick_x * S, (gy + yy + 2) * S)], fill=INK, width=S)
text(x + track_w + 10, gy - 3, "+2.05°C", F(SANS_B, 17), fill=ACCENT)
text(x, gy + 17, "ABOVE PRE-INDUSTRIAL · 1.5°C TICK MARKED", F(SANS, 10), fill=META)

# ---------------------------------------------------------------- numbers band
NB = 764
d.rectangle([MX0 * S, NB * S, MX1 * S, (NB + 46) * S], fill=(28, 27, 25))
hline(MX0, MX1, NB, 2.2, fill=ACCENT)
nums = [("~24", "KILLED IN UKRAINE"), ("3,915", "DECLARED DEAD, NEPAL"),
        ("+2.05°C", "NOVEMBER HEAT"), ("177–65", "INDIA'S VOTE"),
        ("19", "NATIONS IN NEPAL TOLL"), ("<$55k", "BITCOIN")]
nf = F(SERIF_B, 19)
lf2 = F(SANS_B, 9.5)
seg = (MX1 - MX0) / 6
for i, (big, small) in enumerate(nums):
    cx = MX0 + seg * i + seg / 2
    text(cx, NB + 7, big, nf, fill=(224, 58, 62) if i == 2 else (247, 244, 236), anchor="ma")
    text(cx, NB + 31, small, lf2, fill=(170, 164, 152), anchor="ma")

# ---------------------------------------------------------------- zone 4: lower row
Z4Y = 824
d.line([(512 * S, (Z4Y + 2) * S), (512 * S, 918 * S)], fill=HAIR, width=S)

x, w = 32, 456
y = kicker(x, Z4Y, 5, "SOUTH ASIA · NEPAL")
y = para(x, y + 2, "3,915 Missing in Nepal's August Floods Declared Dead",
         F(SERIF_B, 19), w, 23.5, fill=INK)
para(x, y + 5,
     "The ruling covers 3,292 Nepalis and 623 foreigners from 19 countries. "
     "The disaster authority's confirmation ends months of limbo, clearing "
     "families to claim certificates, compensation and benefits.",
     F(SANS, 13), w, 18.5)

x, w = 536, 456
y = kicker(x, Z4Y, 6, "MIDDLE EAST · ISRAEL")
y = para(x, y + 2, "Eisenkot Moves Closer to Unseating Netanyahu",
         F(SERIF_B, 19), w, 23.5, fill=INK)
para(x, y + 5,
     "Allied lawmakers defied Naftali Bennett's rejection of a coalition "
     "reliant on Israel's main Arab factions \u2014 Bennett's own MPs broke "
     "ranks to keep the prime minister-elect's bid alive.",
     F(SANS, 13), w, 18.5)

# ---------------------------------------------------------------- zone 5: in brief
BY = 930
d.rectangle([MX0 * S, BY * S, MX1 * S, 1002 * S], fill=PANEL)
hline(MX0, MX1, BY, 1.6)
text(MX0 + 14, BY + 8, "IN BRIEF", F(SANS_B, 11.5), fill=ACCENT)
briefs = [
    ("RIYADH", "Intercepted Houthi missile debris hits an Olaya office tower, injuring 4."),
    ("NOBEL", "Norway's Labour Party ousts Peace Prize chair Jørgen Watne Frydnes; Trump calls prize \u201chighly political.\u201d"),
    ("INDIA", "The Rajya Sabha, India's upper house, passes bills to expand Parliament and redraw the electoral map, 177–65."),
    ("MARKETS", "Bitcoin falls below $55,000 for the first time since September 2024."),
]
bf = F(SANS, 11.8)
bfb = F(SANS_B, 11.8)
d.line([(512 * S, (BY + 26) * S), (512 * S, 998 * S)], fill=HAIR, width=S)
cells = [(MX0 + 14, BY + 28), (512 + 12, BY + 28), (MX0 + 14, BY + 54), (512 + 12, BY + 54)]
for (cx, cy), (city, txt_) in zip(cells, briefs):
    text(cx, cy, city + "  ", bfb, fill=INK)
    para(cx + tw(city + "  ", bfb), cy, txt_, bf, 468 - tw(city + "  ", bfb) - 14, 14.5)

# ---------------------------------------------------------------- save
out = img.resize((1024, 1024), Image.LANCZOS)
outp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out.save(outp, format="PNG", optimize=True)
print("wrote", outp, out.size, os.path.getsize(outp), "bytes")
