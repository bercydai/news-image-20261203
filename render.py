#!/usr/bin/env python3
"""Render 'THE WORLD DISPATCH' v5 — one-image summary of 3 December 2026.

Layout plan agreed with Gemini (2026-12-04): proven front-page skeleton
(masthead, hero + co-leads, inverted numbers band, illustrated grid + map,
briefs, trust footer) with 8 original woodcut illustrations, 26 stories,
every word legible. PIL at 2x, downsampled to 1024x1024. Deterministic.
Copy: cross-verified against Just Security Early Edition (3 Dec 2026) and
OneTurn's 3 Dec 2026 roundup (BBC/Guardian/Reuters/AP et al. via both).
"""
from PIL import Image, ImageDraw, ImageFont
import os

S = 2
W = 1024 * S
BASE = os.path.dirname(os.path.abspath(__file__))

PAPER = (246, 241, 229)      # #F6F1E5
PANEL = (237, 232, 220)      # #EDE8DC
NAVY = (22, 34, 56)          # #162238
INK = (31, 36, 45)           # #1F242D
BODY = (52, 54, 58)
META = (110, 105, 95)
HAIR = (203, 195, 178)
CRIM = (184, 29, 36)         # #B81D24
OCHRE = (198, 139, 44)       # #C68B2C
CREAM = (246, 241, 229)
LAND = (206, 198, 178)
LAND_DOT = (178, 168, 146)

FD = "/usr/share/fonts/truetype/liberation/"
SERIF_B = FD + "LiberationSerif-Bold.ttf"
SERIF = FD + "LiberationSerif-Regular.ttf"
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


def rect(x, y, w, h, fill):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=fill)


def hline(x, y, w, fill=INK, t=1.0):
    rect(x, y, w, t, fill)


def paste_cover(name, x, y, w, h):
    """Paste an illustration, centre-cropped to cover the box."""
    im = Image.open(os.path.join(BASE, "assets", name)).convert("RGB")
    sw, sh = im.size
    scale = max(w * S / sw, h * S / sh)
    im = im.resize((int(sw * scale + 0.5), int(sh * scale + 0.5)), Image.LANCZOS)
    ox = (im.size[0] - int(w * S)) // 2
    oy = (im.size[1] - int(h * S)) // 2
    im = im.crop((ox, oy, ox + int(w * S), oy + int(h * S)))
    img.paste(im, (int(x * S), int(y * S)))
    d.rectangle([x * S, y * S, (x + w) * S - 1, (y + h) * S - 1], outline=NAVY, width=max(1, S // 1))


def pin_badge(x, y, n, r=10):
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=CRIM)
    text(x, y - 1, str(n), F(SANS_B, 11), fill=CREAM, anchor="ma")


def badge(x, y, label, kind):
    col = {"CONFIRMED": NAVY, "OFFICIAL": (70, 110, 60), "REPORTED": OCHRE}[kind]
    f = F(SANS_B, 8)
    wdt = tw(label, f) + 10
    d.rounded_rectangle([x * S, y * S, (x + wdt) * S, (y + 13) * S], radius=3 * S, fill=col)
    text(x + 5, y + 2.5, label, f, fill=CREAM)
    return wdt


MX = 24            # margin
IW = 1024 - 2 * MX  # inner width 976

# ---------------------------------------------------------------- masthead
f_ear = F(SANS_B, 9.5)
text(MX, 18, "THURSDAY · 3 DECEMBER 2026", f_ear, fill=NAVY)
text(MX, 31, "GLOBAL EDITION — ALL TIMES UTC", F(SANS, 9), fill=META)
r1 = "26 STORIES · 6 CONTINENTS"
r2 = "8 ILLUSTRATED"
text(MX + IW, 18, r1, f_ear, fill=NAVY, anchor="ra")
text(MX + IW, 31, r2, F(SANS, 9), fill=META, anchor="ra")
f_mast = F(SERIF_B, 50)
hline(MX, 44, 215, fill=NAVY, t=0.8)
hline(MX + IW - 215, 44, 215, fill=NAVY, t=0.8)
text(512, 40, "THE WORLD DISPATCH", f_mast, fill=NAVY, anchor="ma")
hline(MX, 96, IW, fill=NAVY, t=3)
hline(MX, 101, IW, fill=NAVY, t=1)
f_deck = F(SERIF_B, 12.5)
text(512, 106, "Tanker burns in the Strait of Hormuz  ·  Kyiv hit for a third day, embassy damaged", f_deck, fill=CRIM, anchor="ma")
text(512, 124, "Nepal declares 3,915 flood missing dead  ·  November heat passes +2.05°C", f_deck, fill=CRIM, anchor="ma")

# ---------------------------------------------------------------- hero (Hormuz)
HY = 146
paste_cover("hormuz.webp", MX, HY, 300, 112)
pin_badge(MX + 16, HY + 16, 1)
hx = MX + 316
hw = MX + IW - hx
text(hx, HY - 2, "STRAIT OF HORMUZ — IRAN", F(SANS_B, 10), fill=CRIM)
hy = HY + 12
for ln in wrap("Tankers Hit Sea Mines and Burn in Hormuz as the Blockade Bites", F(SERIF_B, 22), hw):
    text(hx, hy, ln, F(SERIF_B, 22), fill=NAVY)
    hy += 26
hero_body = ("Iran said more tankers hit sea mines in the strait. U.S. Central Command has turned back "
             "163 commercial vessels in its blockade of Iranian ports, and Tehran threatens energy "
             "infrastructure across the region if its own facilities are hit.")
hy += 4
for ln in wrap(hero_body, F(SERIF, 11.5), hw):
    text(hx, hy, ln, F(SERIF, 11.5), fill=BODY)
    hy += 14
hy += 3
text(hx, hy, "WHY IT MATTERS: ", F(SANS_B, 9.5), fill=CRIM)
text(hx + tw("WHY IT MATTERS: ", F(SANS_B, 9.5)), hy + 1, "A fifth of the world's oil passes this strait.", F(SERIF_I, 10.5), fill=BODY)
badge(hx, hy + 15, "REPORTED · IRAN / CENTCOM", "REPORTED")

# ---------------------------------------------------------------- co-leads
CY = 268
colw = (IW - 20) // 2
for side in range(2):
    cx = MX + side * (colw + 20)
    if side == 0:
        paste_cover("kyiv.webp", cx, CY, 148, 112)
        pin_badge(cx + 14, CY + 14, 2, r=9)
        tx = cx + 160
        twd = colw - 160
        text(tx, CY - 2, "KYIV — UKRAINE", F(SANS_B, 9.5), fill=CRIM)
        for i, ln in enumerate(wrap("Russia Hits Kyiv Mall on Third Day of Daytime Strikes", F(SERIF_B, 16), twd)):
            text(tx, CY + 10 + i * 19, ln, F(SERIF_B, 16), fill=NAVY)
        body = ("A missile struck the Obolon shopping centre. About 24 people were killed across Ukraine "
                "in the day's attacks; an earlier strike damaged the German embassy and the National Opera House.")
        for i, ln in enumerate(wrap(body, F(SERIF, 10.5), twd)):
            text(tx, CY + 50 + i * 13.5, ln, F(SERIF, 10.5), fill=BODY)
        badge(tx, CY + 99, "CONFIRMED · REUTERS / AP", "CONFIRMED")
    else:
        paste_cover("elnino.webp", cx, CY, 148, 112)
        pin_badge(cx + 14, CY + 14, 3, r=9)
        tx = cx + 160
        twd = colw - 160
        text(tx, CY - 2, "GENEVA — CLIMATE · OFFICIAL (WMO)", F(SANS_B, 9.5), fill=CRIM)
        for i, ln in enumerate(wrap("Strongest El Niño on Record to Peak Within Weeks", F(SERIF_B, 16), twd)):
            text(tx, CY + 10 + i * 19, ln, F(SERIF_B, 16), fill=NAVY)
        body = ("The WMO says November hit +2.05°C above pre-industrial levels — a mark models did not "
                "expect for years. It warns 49 million more people face acute food insecurity by end-2027.")
        for i, ln in enumerate(wrap(body, F(SERIF, 10.5), twd)):
            text(tx, CY + 50 + i * 13.5, ln, F(SERIF, 10.5), fill=BODY)
        # anomaly bar: scale 0..2.5, fill 2.05, tick at 1.5
        bx, by, bw = tx, CY + 92, twd - 44
        rect(bx, by + 3, bw, 7, (221, 214, 199))
        rect(bx, by + 3, bw * 2.05 / 2.5, 7, CRIM)
        rect(bx + bw * 1.5 / 2.5, by + 1, 1.5, 11, NAVY)
        text(bx + bw + 5, by - 1, "+2.05°C", F(SANS_B, 11), fill=CRIM)
        text(bx + bw * 1.5 / 2.5, by + 12, "1.5°", F(SANS, 7.5), fill=META, anchor="ma")
hline(MX + colw + 10, CY + 2, 1, fill=HAIR, t=108)

# ---------------------------------------------------------------- numbers band
NY = 398
rect(MX, NY, IW, 56, NAVY)
rect(MX, NY, IW, 2.5, CRIM)
nums = [
    ("~24", "KILLED ACROSS\nUKRAINE"),
    ("3,915", "NEPAL MISSING\nDECLARED DEAD"),
    ("+2.05°C", "NOVEMBER HEAT\nABOVE PRE-INDUSTRIAL"),
    ("163", "SHIPS TURNED BACK\nAT HORMUZ"),
    ("20,000+", "GAZA TENTS\nFLOODED"),
    ("−9%", "BITCOIN\nIN ONE DAY"),
]
cellw = IW / 6
for i, (big, small) in enumerate(nums):
    cx = MX + i * cellw + cellw / 2
    col = (250, 120, 110) if i == 2 else CREAM
    text(cx, NY + 7, big, F(SERIF_B, 21), fill=col, anchor="ma")
    for j, ln in enumerate(small.split("\n")):
        text(cx, NY + 35 + j * 9, ln, F(SANS_B, 7), fill=(198, 205, 218), anchor="ma")
    if i:
        rect(MX + i * cellw, NY + 10, 0.8, 36, (58, 74, 99))
text(MX, NY - 13, "THE DAY IN NUMBERS", F(SANS_B, 9), fill=META)

# ---------------------------------------------------------------- grid + map
GY = 462
slotw = (IW - 2 * 18) // 3   # 313
sloth = 146

MAP = [ln.rstrip("\n") for ln in open(os.path.join(BASE, "assets", "worldgrid.txt"))]

PINS = {  # story number: (lon, lat)
    1: (56.5, 26.5),    # Hormuz
    2: (30.5, 50.4),    # Kyiv
    3: (6.1, 46.2),     # Geneva (WMO)
    4: (85.3, 27.7),    # Kathmandu
    5: (-77.0, 38.9),   # Washington
    6: (35.2, 31.8),    # Jerusalem / Gaza
    7: (38.7, 9.0),     # Addis Ababa
}


def pin_xy(n, x, y, mw, mh, cols, rows):
    lon, lat = PINS[n]
    ci = (lon + 180) / 360 * cols
    ri = (84 - lat) / 140 * rows
    return x + 10 + ci * (mw / cols), y + 24 + ri * (mh / rows)


def card(x, y, img_name, pin, kicker, headline, body, kind):
    paste_cover(img_name, x, y, 116, sloth)
    pin_badge(x + 14, y + 14, pin, r=9)
    tx = x + 124
    twd = slotw - 124 - 4
    text(tx, y + 2, kicker, F(SANS_B, 8), fill=CRIM)
    ly = y + 13
    for ln in wrap(headline, F(SERIF_B, 14.5), twd):
        text(tx, ly, ln, F(SERIF_B, 14.5), fill=NAVY)
        ly += 17
    ly += 2
    for ln in wrap(body, F(SERIF, 10), twd):
        text(tx, ly, ln, F(SERIF, 10), fill=BODY)
        ly += 12.5
    badge(tx, y + sloth - 15, kind, kind)


def map_card(x, y):
    rect(x, y, slotw, sloth, PANEL)
    d.rectangle([x * S, y * S, (x + slotw) * S - 1, (y + sloth) * S - 1], outline=NAVY, width=S)
    text(x + 10, y + 7, "WHERE IT HAPPENED", F(SANS_B, 9.5), fill=NAVY)
    rows = len(MAP)
    cols = max(len(r) for r in MAP)
    mw = slotw - 20
    mh = 90
    cw = mw / cols
    ch = mh / rows
    dot = 1.05
    for ri, row in enumerate(MAP):
        for ci, ch_ in enumerate(row):
            if ch_ == "#":
                px = x + 10 + ci * cw + cw / 2
                py = y + 24 + ri * ch + ch / 2
                d.ellipse([(px - dot) * S, (py - dot) * S, (px + dot) * S, (py + dot) * S], fill=LAND_DOT)
    OFF = {1: (3, 1), 6: (-3, -2), 7: (0, 2)}
    for n in PINS:
        px, py = pin_xy(n, x, y, mw, mh, cols, rows)
        if n in OFF:
            px += OFF[n][0]; py += OFF[n][1]
        r = 6.5
        d.ellipse([(px - r) * S, (py - r) * S, (px + r) * S, (py + r) * S], fill=CRIM)
        text(px, py - 0.5, str(n), F(SANS_B, 7.5), fill=CREAM, anchor="ma")
    text(x + 10, y + sloth - 24, "1 Hormuz · 2 Kyiv · 3 Geneva · 4 Kathmandu", F(SANS, 7.5), fill=META)
    text(x + 10, y + sloth - 14, "5 Washington · 6/8 Jerusalem–Gaza · 7 Addis Ababa", F(SANS, 7.5), fill=META)


gx = [MX, MX + slotw + 18, MX + 2 * (slotw + 18)]
card(gx[0], GY, "nepal.webp", 4, "KATHMANDU — NEPAL",
     "Nepal Declares 3,915 Flood Missing Dead",
     "The ruling lifts the August floods' toll to 5,366, including 623 foreigners. Families can now claim death certificates and state support.",
     "OFFICIAL")
card(gx[1], GY, "nvidia.webp", 5, "WASHINGTON — TECH",
     "Huang Grilled: Chips 'Were Smuggled to China'",
     "Senators questioned Nvidia's chief for three hours. Warren said he lied to Congress; his counsel's closed-door account contradicted him, lawmakers said.",
     "CONFIRMED")
map_card(gx[2], GY)
card(gx[0], GY + sloth + 14, "israel.webp", 6, "JERUSALEM — ISRAEL",
     "Eisenkot Nears Power as Bennett Allies Defect",
     "All six of Bennett's faction partners broke away to negotiate directly with the prime minister-designate, saying voters 'want change'.",
     "REPORTED")
card(gx[1], GY + sloth + 14, "ethiopia.webp", 7, "ADDIS ABABA — ETHIOPIA",
     "Ethiopia Votes for a Presidential System",
     "Parliament approved the constitutional switch for 2027. Abiy Ahmed is expected to become president in April, for a six-year term.",
     "OFFICIAL")
card(gx[2], GY + sloth + 14, "gaza.webp", 8, "GAZA — AID CAMPS",
     "Storm Floods 20,000 Tents; a Boy, 6, Drowns",
     "The second major storm in a month swamped camps for the displaced. Hospitals face fuel shortages as winter closes in.",
     "REPORTED")

# ---------------------------------------------------------------- briefs
BY = GY + 2 * sloth + 24
hline(MX, BY - 8, IW, fill=NAVY, t=2)
text(MX, BY + 2, "ALSO ON THURSDAY", F(SERIF_B, 13), fill=NAVY)
text(MX + tw("ALSO ON THURSDAY", F(SERIF_B, 13)) + 8, BY + 5, "— 18 more stories, one line each", F(SERIF_I, 10), fill=META)

BRIEFS = [
    ("RIYADH", "Houthi missile targeted central Riyadh; debris injured 4. Syria says 4 officers died in a Houthi attack on a Saudi base."),
    ("BEIJING", "Kim Jong Un ends his first state visit to China. Seoul says Beijing has not accepted the North as a nuclear state."),
    ("MAURITANIA", "IOM: 100+ migrants presumed dead after a Senegal boat ran aground; record 15,754 reached the Canaries in Nov."),
    ("BRUSSELS", "Rubio warns NATO the Ukraine war could spread; Poland urges shooting down missiles over Ukraine."),
    ("MOSCOW", "Russia summons UK and French envoys over a disputed Macron–Burnham call both capitals call a forgery."),
    ("OSLO", "Norway ousts the Nobel Peace Prize committee chair, breaking a 125-year tradition a week before the ceremony."),
    ("NEW DELHI", "Parliament expands the lower house from 550 to 850 seats; the bill now goes to state legislatures."),
    ("MARKETS", "Bitcoin fell 9% in a day as tech firms and the NSA urged quantum-resistant encryption; gold rose."),
    ("EUROPE", "Denmark and France to sign a nuclear-deterrence cooperation declaration, citing Russian sabotage and cyberattacks."),
    ("PAPUA", "At least 17 killed, including six children, in unrest after independence-anniversary protests; thousands flee."),
    ("KHARTOUM", "The UAE quits the U.S.-led Sudan peace Quad; the UN condemns a drone strike on an aid guesthouse in Nyala."),
    ("HAITI", "Haitian and Salvadoran troops retake a power plant and coast-guard headquarters in Carrefour from gangs."),
    ("GAZA FORCE", "A U.S.-backed stabilisation force says up to 500 troops could deploy in Gaza within 60 days."),
    ("KENYA", "Commercial oil production begins in Turkana County; the first target is 20,000 barrels a day."),
    ("OTTAWA", "PM Carney says Canada will miss its 2030 Paris climate target and will switch to new indicators."),
    ("CARACAS", "Opposition figure Edmundo González returns from exile in Madrid after more than two years away."),
    ("ORBIT", "The Pentagon says China tested a kinetic anti-satellite weapon in orbit, leaving no debris cloud."),
    ("MADRID", "Spain's PP and Vox open talks to form a government after the election upset Sánchez's left bloc."),
]

bcolw = (IW - 2 * 18) // 3
bcolh = [0, 0, 0]
for i, (lead, body) in enumerate(BRIEFS):
    c = i % 3
    bx = MX + c * (bcolw + 18)
    by = BY + 24 + bcolh[c]
    f_lead = F(SANS_B, 10)
    f_body = F(SANS, 10)
    lead_s = lead + " — "
    lines = wrap(body, f_body, bcolw - tw(lead_s, f_lead))
    text(bx, by, lead_s, f_lead, fill=CRIM)
    text(bx + tw(lead_s, f_lead), by, lines[0], f_body, fill=BODY)
    ly = by + 11.5
    rest = " ".join(lines[1:])
    for ln in wrap(rest, f_body, bcolw):
        text(bx, ly, ln, f_body, fill=BODY)
        ly += 11.5
    bcolh[c] = ly - (BY + 24) + 3

# ---------------------------------------------------------------- footer
FY = 958
rect(MX, FY, IW, 46, PANEL)
rect(MX, FY, IW, 1.5, CRIM)
text(MX + 10, FY + 8, "SOURCING — ", F(SANS_B, 8.5), fill=NAVY)
text(MX + 10 + tw("SOURCING — ", F(SANS_B, 8.5)), FY + 8,
     "CONFIRMED: multiple wires agree · OFFICIAL: state or agency statement · REPORTED: single-party claim · Art: original editorial woodcuts",
     F(SANS, 8.5), fill=BODY)
text(MX + 10, FY + 24, "DATE CHECK — ", F(SANS_B, 8.5), fill=NAVY)
text(MX + 10 + tw("DATE CHECK — ", F(SANS_B, 8.5)), FY + 24,
     "Every story above is dated Thursday 3 December 2026 (UTC). Excluded as NOT 3 Dec: Warren Buffett's death (1 Dec).",
     F(SANS, 8.5), fill=BODY)

# ---------------------------------------------------------------- save
out = img.resize((1024, 1024), Image.LANCZOS)
out.save(os.path.join(BASE, "entry-v5.png"))
print("saved entry-v5.png", os.path.getsize(os.path.join(BASE, "entry-v5.png")), "bytes")
