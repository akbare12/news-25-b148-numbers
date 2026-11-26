#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261125 (trial b148, NUMBERS).

50 stories: 3 heroes + 10 cards + 37 ALSO. All events 25 November 2026.
Header: Wednesday 25 November 2026. Stdlib-free render (PIL, build-time only).
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BG = (255, 255, 255)
INK = (17, 24, 39)
NAVY = (14, 27, 46)
RED = (192, 57, 43)
TEAL = (14, 124, 123)
GOLD = (183, 121, 31)
GRAY = (107, 114, 128)
LIGHT = (238, 242, 247)
BORDER = (209, 213, 219)
GREEN = (21, 128, 61)

STRIP = ["50 STORIES", "14 TARIFF TARGETS", "KOSPI -6.16%", "BTC BELOW $60K", "DOW +0.33%"]
TIMELINE = [
    "00:18 UTC - TARIFF PLAN UNVEILED",
    "08:18 BEIJING - SHENZHOU-24 LIFTS OFF",
    "11:47 UTC - KOSPI CLOSES -6.16%",
    "21:15 UTC - DOW ERASES 1,100-PT DROP",
]
# heroes: kicker, headline, stat, deck, why, scene, chip, accent
HEROES = [
    ("TRADE WAR  |  WASHINGTON", "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
     "20%  CHINA - TOP RATE",
     "USTR cites excess capacity. Duties could top 40% if the truce fails.",
     "Higher prices on imports from Asia's biggest exporters.",
     "tariff", "C", RED),
    ("MARKETS  |  SEOUL", "KOSPI CRASHES AS CHIP STOCKS PLUNGE",
     "-6.16%  KOSPI",
     "Samsung -9.87%, Hynix -11.05% as tariff fears hammer chips.",
     "Asia's chip engine lost a day of value in hours.",
     "kospi", "C", NAVY),
    ("SPACE  |  JIUQUAN", "SHENZHOU-24 BLASTS OFF WITH FIRST FOREIGN FLYER",
     "08:18  BEIJING",
     "Docking ~3.5 hours later. Pakistan's Ali, 40, first foreign astronaut.",
     "China opens its station to the world - a first.",
     "rocket", "C", TEAL),
]
# cards: num, kicker, headline, deck, chip, scene
CARDS = [
    (1, "GAZA  |  SHATI", "HAMAS SECURITY CHIEF KILLED IN SHATI STRIKE",
     "COL. MOHAMMAD ABUELOUF, 47 - WIFE + 2 CHILDREN DIE IN SHATI", "R", "gaza"),
    (2, "INDONESIA  |  BOGOR", "9 DEAD, 17 TRAPPED IN BOGOR GOLD MINE FLOOD",
     "Pongkor / Mt Butak. 11 escape as river water floods the shafts.", "C", "mine"),
    (3, "MARKETS  |  TAIPEI", "TAIWAN CHIP STOCKS LEAD ASIAN ROUT",
     "TWII down 5.1% at its worst point; chip-heavy markets hit hardest.", "C", "chip"),
    (4, "MARKETS  |  NEW YORK", "DOW ERASES 1,100-PT DROP TO CLOSE HIGHER",
     "Dow +0.33% at 50,182.95. S&P -0.25%, Nasdaq -0.62%.", "C", "dow"),
    (5, "CRYPTO  |  GLOBAL", "BITCOIN SLIPS BELOW $60,000 AGAIN",
     "Tariff fears wipe out the rebound; tech swings drag crypto down.", "C", "bitcoin"),
    (6, "USA  |  WASHINGTON", "US TREASURY HIT BY CYBERATTACK",
     "FinCEN money-laundering tracking systems taken offline.", "R", "treasury"),
    (7, "ECONOMY  |  USA", "INFLATION 3.8% CEMENTS DECEMBER HIKE BETS",
     "PCE 3.8%, core 3.3% vs 3.2% forecast; more hikes eyed next year.", "C", "pce"),
    (8, "ECONOMY  |  SEOUL", "BANK OF KOREA RESUMES RATE HIKES",
     "Third hike this year as inflation stays well above target.", "C", "bok"),
    (9, "ECONOMY  |  USA", "JOBLESS CLAIMS FALL TO 189,000",
     "Claims down 13,000 in the week; labour stays tight.", "C", "jobs"),
    (10, "TRADE  |  ASIA", "US ADDS 7 SE ASIA FIRMS TO ENTITY LIST",
     "Megaspeed among firms hit by new Commerce export curbs.", "C", "entity"),
]
ALSO = [
    ("MSCI Asia-Pacific ex-Japan -2.3%", "C"),
    ("Nikkei slides -3.7% on tariff fears", "C"),
    ("S&P 500 -0.25% at 7,182.78", "C"),
    ("Nasdaq -0.62% at 23,585.80", "C"),
    ("IBIT outflows $4.17B this month", "C"),
    ("Spot BTC ETFs -$231.6M, 6th day out", "C"),
    ("Walmart -0.3%, holds buy point", "C"),
    ("Target -3% on tariff fears", "C"),
    ("Dollar Tree falls close to 2%", "C"),
    ("HP jumps on earnings", "C"),
    ("Best Buy rises 2nd straight day", "C"),
    ("Home Depot, Lowe's gain anyway", "C"),
    ("Copper heads for worst month in a decade", "R"),
    ("Durable goods orders +0.2% to $346.7B", "C"),
    ("EU levies capped at 15% in plan", "C"),
    ("India faces up to 25% if no deal", "R"),
    ("Vietnam faces 20% top levy", "C"),
    ("New duties earliest next year", "C"),
    ("Chips, autos, steel exempt", "C"),
    ("Apple reverses fractionally higher", "C"),
    ("Caterpillar hovers near 2026 lows", "C"),
    ("Lululemon, Deckers gain", "C"),
    ("Diageo gains in London", "C"),
    ("December hike bets firm after PCE", "R"),
    ("Korea hikes rates 3rd time in 2026", "C"),
    ("Australia shares lower on inflation", "C"),
    ("Kospi fell as much as 6.4% intraday", "C"),
    ("Japan chip shares slide with region", "R"),
    ("Hegseth in Caracas restores US-Venezuela military ties", "R"),
    ("World trade flows surge in Q3 on AI goods", "C"),
    ("USTR probe names 16 partners; duties on 14", "C"),
    ("Crypto tracks tech swings", "R"),
    ("Nasdaq plunged as much as 4.5% intraday", "C"),
    ("Hot inflation + strong growth raise hike risk", "R"),
    ("Walmart holds 131.82 buy point", "C"),
    ("Grainger gains among Dow peers", "C"),
    ("New 20% levy stacks atop legacy 25% China tariffs", "C"),
]
LEFT_OUT_1 = "Huawei verdict 24 Nov  |  PIF Tower strike 24 Nov  |  Sudan strikes 24 Nov"
LEFT_OUT_2 = "Nvidia CEO reinstated 23 Nov  |  Hormuz mine claims 23-24 Nov"
# map pins: name, x (0..1 of map area), y (0..1)
PINS = [
    ("Washington", 0.20, 0.30), ("Caracas", 0.27, 0.62),
    ("London", 0.47, 0.22), ("Gaza", 0.56, 0.42),
    ("Seoul", 0.84, 0.36), ("Taipei", 0.86, 0.54),
    ("Jiuquan", 0.73, 0.16), ("Bogor", 0.83, 0.68),
    ("Tokyo", 0.91, 0.26),
]
BANNED = ["Hormuz", "Houthi", "Ras Tanura", "Riyadh", "Nvidia", "Huawei",
          "October", "January", "1 Jan", "COP31 failure", "COP31 collapse",
          "186", "161", "Tuesday"]

def F(bold, size):
    return ImageFont.truetype(FB if bold else FR, size)


def fit(d, text, max_w, size, bold=False):
    """Shrink until it fits; the FITTED font is what gets drawn (never discarded)."""
    s = size
    while s > 6:
        f = F(bold, s)
        if d.textlength(text, font=f) <= max_w:
            return f
        s -= 1
    raise AssertionError("cannot fit %r into %dpx" % (text, max_w))


def wrap(d, text, f, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_fit(d, xy, text, max_w, size, bold=False, fill=INK):
    f = fit(d, text, max_w, size, bold)
    d.text(xy, text, font=f, fill=fill)
    return d.textbbox(xy, text, font=f)


def chip(d, x, y, code):
    """[C]/[R]/[CL] chip; returns its bbox."""
    f = F(True, 10)
    tw = d.textlength("[" + code + "]", font=f)
    w = int(tw) + 8
    col = GREEN if code == "C" else (GOLD if code == "R" else RED)
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, outline=col, width=1)
    d.text((x + 4, y + 2), "[" + code + "]", font=f, fill=col)
    return (x, y, x + w, y + 15)


def scene(d, kind, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=BORDER)
    cx, cy = x + w // 2, y + h // 2
    if kind == "tariff":
        vals = [0.35, 0.55, 0.45, 0.8, 1.0]
        bw = w // 7
        for i, v in enumerate(vals):
            bh = int((h - 10) * v)
            d.rectangle([x + 8 + i * (bw + 2), y + h - 5 - bh,
                         x + 8 + i * (bw + 2) + bw, y + h - 5], fill=accent)
        d.text((x + 6, y + 3), "20%", font=F(True, 11), fill=accent)
    elif kind == "kospi":
        pts = [(x + 6 + i * (w - 12) // 5, y + 6 + int((h - 12) * (i / 5) ** 1.4))
               for i in range(6)]
        d.line(pts, fill=accent, width=3)
        d.text((x + 6, y + 3), "-6.16%", font=F(True, 11), fill=accent)
    elif kind == "rocket":
        nb = y + int(h * 0.45)   # nose base
        bb = y + int(h * 0.82)   # body bottom
        d.polygon([(cx, y + 1), (cx - 7, nb), (cx + 7, nb)], fill=accent)
        d.rectangle([cx - 7, nb, cx + 7, bb], fill=accent)
        d.polygon([(cx - 7, bb), (cx - 13, y + h - 1), (cx - 7, bb - 2)],
                  fill=GOLD)
        d.polygon([(cx + 7, bb), (cx + 13, y + h - 1), (cx + 7, bb - 2)],
                  fill=GOLD)
        d.ellipse([cx - 3, nb + 2, cx + 3, nb + 8], fill=BG)
    elif kind == "gaza":
        for i, bh in enumerate([0.7, 0.45, 0.9, 0.6]):
            bw = w // 5
            d.rectangle([x + 6 + i * (bw + 3), y + h - 5 - int((h - 10) * bh),
                         x + 6 + i * (bw + 3) + bw, y + h - 5], fill=(90, 90, 96))
        d.line([x + 4, y + 8, x + w - 4, y + h - 8], fill=accent, width=2)
    elif kind == "mine":
        d.rectangle([cx - 8, y + 3, cx + 8, y + h - 5], fill=(60, 60, 66))
        d.line([x + 6, y + 6, cx - 8, y + 6], fill=accent, width=2)
        d.line([cx + 8, y + 6, x + w - 6, y + 6], fill=accent, width=2)
        d.text((x + w - 34, y + 3), "100m", font=F(True, 10), fill=accent)
    elif kind == "chip":
        d.rectangle([cx - 16, cy - 11, cx + 16, cy + 11], outline=accent, width=2)
        for i in range(3):
            d.line([cx - 22, cy - 7 + i * 7, cx - 16, cy - 7 + i * 7], fill=accent, width=2)
            d.line([cx + 16, cy - 7 + i * 7, cx + 22, cy - 7 + i * 7], fill=accent, width=2)
        d.text((cx - 6, cy - 7), "AI", font=F(True, 11), fill=accent)
    elif kind == "dow":
        pts = [(x + 6 + i * (w - 12) // 5,
                y + h - 8 - int((h - 16) * v)) for i, v in
               enumerate([0.7, 0.45, 0.3, 0.55, 0.85])]
        d.line(pts, fill=GREEN, width=3)
        d.text((x + 6, y + 3), "+0.33%", font=F(True, 11), fill=GREEN)
    elif kind == "bitcoin":
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=GOLD)
        d.text((cx - 6, cy - 8), "B", font=F(True, 14), fill=BG)
    elif kind == "treasury":
        d.rectangle([cx - 12, cy - 4, cx + 12, cy + 12], outline=accent, width=2)
        d.arc([cx - 8, cy - 14, cx + 8, cy + 2], 180, 360, fill=accent, width=2)
        d.ellipse([cx - 2, cy + 1, cx + 2, cy + 5], fill=accent)
    elif kind == "pce":
        vals = [0.4, 0.5, 0.6, 0.75, 0.9]
        bw = w // 7
        for i, v in enumerate(vals):
            bh = int((h - 10) * v)
            d.rectangle([x + 8 + i * (bw + 2), y + h - 5 - bh,
                         x + 8 + i * (bw + 2) + bw, y + h - 5], fill=accent)
    elif kind == "bok":
        for i in range(3):
            bw = w // 5
            d.rectangle([x + 8 + i * (bw + 4), y + 10,
                         x + 8 + i * (bw + 4) + bw, y + h - 10], fill=accent)
        d.rectangle([x + 4, y + 6, x + w - 4, y + 10], fill=accent)
    elif kind == "jobs":
        d.line([(x + 8, y + h - 8), (cx, y + 6), (x + w - 8, y + h - 8)],
               fill=GREEN, width=3)
        d.text((x + 6, y + 3), "189K", font=F(True, 10), fill=GREEN)
    elif kind == "entity":
        for i in range(3):
            d.rectangle([x + 8, y + 6 + i * 9, x + w - 8, y + 12 + i * 9],
                        outline=accent, width=1)
            d.text((x + 11, y + 6 + i * 9 - 1), "X", font=F(True, 8), fill=accent)
    else:
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=accent)

def no_overlap(boxes, label):
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                raise AssertionError("%s overlap: %s vs %s" % (label, a, b))


def render():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # ---- top number strip ----
    d.rectangle([0, 0, W, 36], fill=NAVY)
    slot = W // len(STRIP)
    strip_boxes = []
    for i, t in enumerate(STRIP):
        x0 = i * slot
        f = fit(d, t, slot - 16, 14, bold=True)
        tw = d.textlength(t, font=f)
        bx = x0 + (slot - tw) // 2
        d.text((bx, 10), t, font=f, fill=BG)
        strip_boxes.append((bx, 10, bx + tw, 24))
    no_overlap(strip_boxes, "strip")
    # ---- UTC timeline strip ----
    d.rectangle([0, 36, W, 60], fill=LIGHT)
    d.line([0, 60, W, 60], fill=BORDER)
    tslot = W // len(TIMELINE)
    tl_boxes = []
    for i, t in enumerate(TIMELINE):
        x0 = i * tslot
        f = fit(d, t, tslot - 14, 11, bold=True)
        tw = d.textlength(t, font=f)
        bx = x0 + (tslot - tw) // 2
        d.text((bx, 44), t, font=f, fill=INK)
        tl_boxes.append((bx, 44, bx + tw, 56))
    no_overlap(tl_boxes, "timeline")
    # ---- header ----
    d.text((8, 66), "THE WORLD IN ONE PAGE", font=F(True, 12), fill=RED)
    d.text((8, 84), "Wednesday 25 November 2026", font=F(True, 24), fill=INK)
    badge = "50 STORIES"
    bf = F(True, 16)
    bw = int(d.textlength(badge, font=bf)) + 24
    d.rounded_rectangle([W - 8 - bw, 68, W - 8, 100], radius=6, fill=NAVY)
    d.text((W - 8 - bw + 12, 76), badge, font=bf, fill=BG)
    d.text((8, 106), "Three heroes, ten top stories, thirty-seven more - every story dated today.",
           font=F(False, 10), fill=GRAY)
    # ---- heroes ----
    hy, hh = 122, 172
    hw = (W - 16 - 16) // 3
    for i, (kick, head, stat, deck, why, kind, code, accent) in enumerate(HEROES):
        x = 8 + i * (hw + 8)
        d.rectangle([x, hy, x + hw, hy + hh], outline=BORDER, width=1)
        d.rectangle([x, hy, x + hw, hy + 5], fill=accent)
        d.text((x + 8, hy + 10), kick, font=F(True, 9), fill=accent)
        cbox = chip(d, x + hw - 34, hy + 10, code)
        # headline: fit per line, wrapped, fitted font actually drawn
        hf = fit(d, head, hw - 16, 15, bold=True)
        hlines = wrap(d, head, hf, hw - 16)
        assert len(hlines) <= 2, "hero headline too long: %r" % head
        yy = hy + 30
        for ln in hlines:
            assert d.textlength(ln, font=hf) <= hw - 16
            d.text((x + 8, yy), ln, font=hf, fill=INK)
            yy += 18
        sf = fit(d, stat, hw - 16, 16, bold=True)
        d.text((x + 8, yy + 2), stat, font=sf, fill=accent)
        yy += 22
        df = F(False, 10)
        dlines = wrap(d, deck, df, hw - 16)
        assert len(dlines) <= 2, "hero deck too long: %r" % deck
        for ln in dlines:
            d.text((x + 8, yy), ln, font=df, fill=INK)
            yy += 12
        # WHY IT MATTERS on its own line
        d.text((x + 8, yy + 2), "WHY IT MATTERS:", font=F(True, 9), fill=RED)
        yy += 13
        wf = F(False, 10)
        wlines = wrap(d, why, wf, hw - 16)
        assert len(wlines) <= 1, "hero why too long: %r" % why
        d.text((x + 8, yy), wlines[0], font=wf, fill=INK)
        # mini scene strip at the bottom of the hero card
        scene(d, kind, x + 8, hy + hh - 30, hw - 16, 22, accent)
    # ---- 10 cards, 2 rows x 5 ----
    cw = (W - 16 - 24) // 5
    chh = 146
    for idx, (num, kick, head, deck, code, kind) in enumerate(CARDS):
        row, col = divmod(idx, 5)
        x = 8 + col * (cw + 6)
        y = 302 + row * (chh + 6)
        d.rectangle([x, y, x + cw, y + chh], outline=BORDER, width=1)
        # number badge (top-left) and chip (top-right), >=8px apart
        d.ellipse([x + 6, y + 6, x + 26, y + 26], fill=NAVY)
        nf = F(True, 11)
        ntxt = str(num)
        d.text((x + 16 - d.textlength(ntxt, font=nf) / 2, y + 9), ntxt,
               font=nf, fill=BG)
        cbox = chip(d, x + cw - 36, y + 8, code)
        assert cbox[0] - 26 >= 8, "badge/chip gap <8px on card %d" % num
        d.text((x + 32, y + 9), kick, font=F(True, 8), fill=GRAY)
        hf, hlines = None, None
        for _s in range(11, 7, -1):
            _f = F(True, _s)
            _l = wrap(d, head, _f, cw - 12)
            if len(_l) <= 3:
                hf, hlines = _f, _l
                break
        assert hf is not None, "card headline too long: %r" % head
        yy = y + 32
        for ln in hlines:
            assert d.textlength(ln, font=hf) <= cw - 12
            d.text((x + 6, yy), ln, font=hf, fill=INK)
            yy += 13
        df = F(False, 9)
        dlines = wrap(d, deck, df, cw - 12)
        assert len(dlines) <= 3, "card deck too long: %r" % deck
        for ln in dlines:
            d.text((x + 6, yy), ln, font=df, fill=INK)
            yy += 12
        scene(d, kind, x + 6, y + chh - 30, cw - 12, 24, NAVY)
    return img, d

def draw_map(d):
    d.text((8, 606), "WHERE IT HAPPENED", font=F(True, 12), fill=INK)
    d.line([8, 622, 180, 622], fill=RED, width=2)
    mx, my, mw, mh = 8, 626, W - 16, 72
    d.rectangle([mx, my, mx + mw, my + mh], fill=(226, 235, 244),
                outline=BORDER)
    # rough continent blobs (stylised, not to scale)
    land = (203, 213, 225)
    d.polygon([(mx + 30, my + 14), (mx + 150, my + 8), (mx + 190, my + 26),
               (mx + 150, my + 44), (mx + 60, my + 48), (mx + 24, my + 30)],
              fill=land)
    d.polygon([(mx + 210, my + 44), (mx + 250, my + 40), (mx + 262, my + 62),
               (mx + 230, my + 68), (mx + 208, my + 58)], fill=land)
    d.polygon([(mx + 430, my + 10), (mx + 500, my + 8), (mx + 520, my + 30),
               (mx + 480, my + 44), (mx + 440, my + 34)], fill=land)
    d.polygon([(mx + 470, my + 34), (mx + 540, my + 30), (mx + 560, my + 52),
               (mx + 520, my + 68), (mx + 480, my + 60)], fill=land)
    d.polygon([(mx + 560, my + 10), (mx + 900, my + 6), (mx + 960, my + 26),
               (mx + 900, my + 48), (mx + 700, my + 52), (mx + 580, my + 34)],
              fill=land)
    d.polygon([(mx + 880, my + 56), (mx + 940, my + 54), (mx + 950, my + 68),
               (mx + 890, my + 70)], fill=land)
    boxes = []
    for name, fx, fy in PINS:
        px, py = mx + int(fx * mw), my + int(fy * mh)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED, outline=BG)
        f = F(True, 9)
        tw = d.textlength(name, font=f)
        # labels on the right, except near the right edge: on the left
        if fx > 0.78:
            lx = px - 6 - tw
        else:
            lx = px + 7
        ly = py - 5
        d.text((lx, ly), name, font=f, fill=INK)
        boxes.append((lx, ly, lx + tw, ly + 11))
    no_overlap(boxes, "map labels")


def draw_also(d):
    d.text((8, 704), "ALSO TODAY  -  37 MORE STORIES", font=F(True, 12), fill=INK)
    d.line([8, 720, 300, 720], fill=RED, width=2)
    d.text((W - 260, 706), "C = confirmed   R = reported   CL = claim",
           font=F(False, 9), fill=GRAY)
    colw = (W - 16 - 12) // 3
    rows = 13
    rh = 16.5
    for i, (text, code) in enumerate(ALSO):
        col, row = divmod(i, rows)
        x = 8 + col * (colw + 6)
        y = 726 + row * rh
        num = "%d." % (i + 1)
        nf = F(True, 10)
        nw = d.textlength(num, font=nf)
        d.text((x, y), num, font=nf, fill=RED)
        cbox = chip(d, x + colw - 34, y - 1, code)
        avail = (x + colw - 34 - 6) - (x + nw + 4)
        f = fit(d, text, avail, 10)
        assert d.textlength(text, font=f) <= avail, "ALSO too long: %r" % text
        d.text((x + nw + 4, y), text, font=f, fill=INK)


def draw_datecheck(d):
    d.rectangle([0, 946, W, H], fill=NAVY)
    d.text((8, 952), "DATE CHECK  -  LEFT OUT: NOT 25 NOV",
           font=F(True, 12), fill=(255, 214, 64))
    for j, line in enumerate([LEFT_OUT_1, LEFT_OUT_2]):
        f = fit(d, line, W - 16, 11)
        d.text((8, 970 + j * 17), line, font=f, fill=BG)
    d.text((8, 1006), "Sources: Reuters, IBD, Morningstar, CryptoNews, Argus, BBC, West Java Police.",
           font=F(False, 8), fill=(148, 163, 184))


def main():
    # ---- content guards ----
    assert len(HEROES) + len(CARDS) + len(ALSO) == 50, "story count != 50"
    assert len(ALSO) == 37 and len(CARDS) == 10 and len(HEROES) == 3
    left_items = [s.strip() for s in (LEFT_OUT_1 + " | " + LEFT_OUT_2).split("|")]
    assert left_items == ["Huawei verdict 24 Nov", "PIF Tower strike 24 Nov",
                          "Sudan strikes 24 Nov", "Nvidia CEO reinstated 23 Nov",
                          "Hormuz mine claims 23-24 Nov"], left_items
    body = " ".join([h[1] + " " + h[3] + " " + h[4] for h in HEROES] +
                    [c[2] + " " + c[3] for c in CARDS] +
                    [a[0] for a in ALSO] +
                    [p[0] for p in PINS] + STRIP + TIMELINE)
    for bad in BANNED:
        assert bad not in body, "banned text in body: %r" % bad
    for h in HEROES:
        assert h[4].count("WHY IT MATTERS") == 0  # label drawn separately
    img, d = render()
    draw_map(d)
    draw_also(d)
    draw_datecheck(d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    data = open(out, "rb").read()
    print("entry.png %d bytes sha256=%s" % (len(data), hashlib.sha256(data).hexdigest()))
    assert len(data) < 1024 * 1024, "entry.png over 1 MiB"
    assert img.size == (1024, 1024)


if __name__ == "__main__":
    main()
