#!/usr/bin/env python3
"""Rail front page: Thursday 3 December 2026 world news, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
CREAM = (247, 242, 231); INK = (24, 28, 38); RAIL = (16, 36, 62)
AMBER = (232, 163, 61); RED = (192, 57, 43); TEAL = (27, 122, 110)
PAPER = (255, 253, 247); GREY = (96, 102, 114); LINE = (198, 190, 172)
SKY = (174, 205, 224); SAND = (238, 214, 170); SEA = (84, 138, 178)

def font(size, bold=False, serif=False):
    names = []
    if serif:
        names = ["DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf",
                 "LiberationSerif-Bold.ttf" if bold else "LiberationSerif-Regular.ttf"]
    else:
        names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
                 "LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"]
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"):
        for n in names:
            p = base + n
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text_block(d, x, y, text, f, fill, width, leading, max_lines=9):
    for ln in wrap(d, text, f, width)[:max_lines]:
        d.text((x, y), ln, font=f, fill=fill); y += leading
    return y

LEADS = [
 ("1", "EUROPE · WAR", "Kyiv mall strike kills 4",
  "Obolon mall hit; 6 dead, 53 hurt, third day of attacks.",
  "Reuters · BBC — CONFIRMED", "kyiv"),
 ("2", "MIDEAST · ENERGY", "Tanker explodes on Hormuz mine",
  "IRGC: tanker burned on southern route. Toll unconfirmed.",
  "Reuters via IRGC — CLAIM", "tanker"),
 ("3", "MARKETS · CRYPTO", "Crypto value plunges below $2 trillion",
  "Bitcoin two-year low; AI encryption warning issued.",
  "Reuters · BBC — CONFIRMED", "chart"),
]

CARDS = [
 ("4", "MIDEAST · GAZA", "500 peacekeepers to Rafah in 60 days",
  "First deployment set; mission: disarm Hamas.", "Reuters", "tent"),
 ("5", "MIDEAST · GAZA", "Winter rain floods Gaza tent camps",
  "Boy drowns; 20,000+ tents flooded.", "BBC · Reuters", "rain"),
 ("6", "MIDEAST · ISRAEL", "Eisenkot coalition bid back on track",
  "Six lawmakers break ranks; bid to oust Netanyahu revives.", "Reuters", "knesset"),
 ("7", "TECH · USA", "Senators grill Nvidia chief",
  "Huang grilled on chips, alleged spy affair.", "AP · Reuters", "chip"),
 ("8", "ASIA · INDIA", "Seat-expansion bills pass",
  "Rajya Sabha clears delimitation reform.", "BBC", "parliament"),
 ("9", "CLIMATE · GLOBAL", "El Nino strongest since records began",
  "WMO: record event, warming threshold passed.", "WMO · BBC", "sun"),
 ("10", "ASIA · NEPAL", "4,000 flood-missing confirmed dead",
  "Flood toll 5,366; families get support.", "BBC · AP", "flood"),
 ("11", "EUROPE · FRANCE", "Le Pen: no billions more for Ukraine",
  "Debt 119% of output; aid would end.", "Reuters", "euro"),
 ("12", "AFRICA · BOTSWANA", "40+ elephants die at pump",
  "Kalahari deaths probed; herd 130,000+.", "BBC", "elephant"),
 ("13", "AMERICAS · CANADA", "Carney: climate target slips",
  "Bill C-39 passes; 2030 goal dropped.", "BBC", "leaf"),
]

ALSO = [
 ("14", "EUROPE", "Denmark, France nuclear pact", "Reuters"),
 ("15", "EUROPE", "Norway ousts Nobel Peace Prize chair in rare move", "BBC"),
 ("16", "EUROPE", "Ukraine switches reference to euro", "Reuters"),
 ("17", "EUROPE", "Rubio: Russia not serious on peace", "Reuters"),
 ("18", "EUROPE", "Moscow summons UK, French envoys", "Reuters"),
 ("19", "EUROPE", "EU agrees tougher visa checks for Russians", "EU"),
 ("20", "EUROPE", "France services PMI 47.7", "Reuters"),
 ("21", "MIDEAST", "Syria navy chief, 3 officers killed in Saudi", "AP · CLAIM"),
 ("22", "MIDEAST", "Houthi missile debris injures 4 in Riyadh tower", "Al Jazeera"),
 ("23", "MIDEAST", "Hamilton: Gaza children starve amid billionaires", "Reuters"),
 ("24", "ASIA", "China unveils stealth fighter", "SCMP"),
 ("25", "ASIA", "China to regulate human-robot ties", "BBC"),
 ("26", "ASIA", "Beijing cracks down on microdrama tropes", "BBC"),
 ("27", "TECH", "EU charges Meta over AI scam ads", "EC"),
 ("28", "TECH", "Nvidia chips trained Iran satellite AI", "CNBC"),
 ("29", "USA", "Supreme Court divided over assault-rifle bans", "AP"),
 ("30", "USA", "Afghans who aided US forces face deportation", "BBC"),
 ("31", "USA", "Jobless claims fall to 57.5-year low", "Reuters"),
 ("32", "USA", "California sues Kalshi as illegal sports gambling", "Hill"),
 ("33", "USA", "Epstein estate $35m deal approved", "Reuters"),
 ("34", "AMERICAS", "Mexico talks on Russia recruits", "Reuters"),
 ("35", "AFRICA", "15,754 migrants reached Canaries", "BBC"),
 ("36", "AFRICA", "Malawi motorists queue days in fuel crisis", "BBC"),
 ("37", "AFRICA", "Ethiopia backs plan for Abiy to become president", "BBC"),
 ("38", "AFRICA", "Nigeria seeks audit of Chinese firms", "BBC"),
 ("39", "GLOBAL", "Vatican faults Church on survivors", "Reuters"),
 ("40", "FINANCE", "US cuts Pakistani bank UAE branches", "Reuters"),
 ("41", "MARKETS", "Nasdaq +0.3%; IBM +8.7%", "Reuters"),
 ("42", "CULTURE", "Bad Bunny tops Spotify fifth time", "Spotify"),
 ("43", "SPORT", "Women's World Cup cheap tickets", "FIFA"),
 ("44", "OCEANIA", "Murdoch nephew quits boards", "BBC"),
 ("45", "AMERICAS", "Bolivia ex-army chief guilty of 2024 uprising", "BBC"),
]

DATE_CHECK = ("DATE CHECK — all 45 stories happened or were first reported Thu 3 Dec 2026. "
  "Excluded: Zelenskyy 2 Dec air-defence appeal, 25 killed in Ukraine 2 Dec, Mauritania boat 2 Dec. CLAIM = one side's account.")

def scene(d, kind, x, y, w, h):
    tile = Image.new("RGB", (w, h), SKY)
    td = ImageDraw.Draw(tile)
    _scene_draw(td, kind, 0, 0, w, h)
    d._image.paste(tile, (x, y))
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)

def _scene_draw(d, kind, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    gy = y + h - max(10, h // 5)
    d.rectangle([x, gy, x + w, y + h], fill=SAND)
    cx, cy = x + w // 2, y + h // 2
    if kind == "kyiv":
        for i, bh in enumerate((34, 52, 42, 60, 30)):
            bx = x + 8 + i * (w - 16) // 5
            d.rectangle([bx, gy - bh, bx + (w - 24) // 5, gy], fill=(70, 78, 96))
        d.ellipse([cx - 26, y + 6, cx + 26, y + 30], fill=(120, 120, 128))
        d.polygon([(cx, y + 26), (cx - 8, gy - 34), (cx + 10, gy - 34)], fill=RED)
        d.ellipse([cx - 14, gy - 44, cx + 16, gy - 18], fill=(240, 140, 40))
    elif kind == "tanker":
        d.rectangle([x, gy - 6, x + w, y + h], fill=SEA)
        d.polygon([(x + 14, gy - 8), (x + w - 14, gy - 8), (x + w - 30, gy + 8), (x + 30, gy + 8)], fill=(52, 58, 70))
        d.rectangle([x + w - 52, gy - 34, x + w - 30, gy - 8], fill=PAPER)
        d.ellipse([cx - 30, y + 4, cx + 6, y + 34], fill=(240, 140, 40))
        d.ellipse([cx - 16, y + 14, cx + 22, y + 40], fill=(200, 70, 40))
    elif kind == "chart":
        pts = [(x + 10 + i * (w - 20) // 6, y + 14 + int((i * i) * (h - 34) / 36)) for i in range(7)]
        d.line(pts, fill=RED, width=4)
        for px, py in pts: d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
        d.ellipse([x + w - 44, y + 8, x + w - 12, y + 40], fill=AMBER, outline=INK, width=2)
        d.text((x + w - 36, y + 14), "B", font=font(20, True), fill=INK)
    elif kind == "tent":
        for i in range(3):
            tx = x + 8 + i * (w - 16) // 3
            d.polygon([(tx, gy), (tx + (w - 24) // 6, gy - h // 3), (tx + (w - 24) // 3, gy)], fill=(226, 222, 208), outline=GREY)
    elif kind == "rain":
        d.ellipse([x + 10, y + 6, x + w - 10, y + 30], fill=(110, 118, 132))
        for i in range(9):
            rx = x + 12 + i * (w - 24) // 8
            d.line([(rx, y + 32), (rx - 5, gy - 4)], fill=SEA, width=2)
        d.rectangle([x, gy + 2, x + w, y + h], fill=SEA)
    elif kind == "knesset":
        d.rectangle([x + 14, gy - h // 2, x + w - 14, gy], fill=(214, 204, 182), outline=GREY)
        for i in range(6):
            px = x + 24 + i * (w - 48) // 5
            d.line([(px, gy - h // 2), (px, gy)], fill=GREY, width=3)
        d.polygon([(cx - 8, y + 8), (cx + 8, y + 8), (cx, y + 24)], fill=TEAL)
    elif kind == "chip":
        d.rectangle([cx - 30, cy - 26, cx + 30, cy + 26], fill=(30, 90, 60), outline=INK, width=2)
        d.rectangle([cx - 16, cy - 13, cx + 16, cy + 13], fill=(20, 40, 34))
        for i in range(5):
            px = cx - 24 + i * 12
            d.line([(px, cy - 26), (px, cy - 36)], fill=INK, width=3)
            d.line([(px, cy + 26), (px, cy + 36)], fill=INK, width=3)
    elif kind == "parliament":
        d.rectangle([x + 12, gy - h // 3, x + w - 12, gy], fill=(222, 196, 160), outline=GREY)
        d.ellipse([cx - 22, gy - h // 3 - 26, cx + 22, gy - h // 3 + 8], fill=(190, 150, 104), outline=GREY)
        d.line([(cx, gy - h // 3 - 26), (cx, gy - h // 3 - 40)], fill=INK, width=2)
        d.polygon([(cx, gy - h // 3 - 40), (cx + 18, gy - h // 3 - 34), (cx, gy - h // 3 - 28)], fill=(240, 140, 40))
    elif kind == "sun":
        d.ellipse([cx - 26, y + 6, cx + 26, y + 58], fill=(244, 166, 40), outline=RED, width=3)
        for a in range(0, 360, 30):
            r = math.radians(a)
            d.line([(cx + 32 * math.cos(r), y + 32 + 32 * math.sin(r)),
                    (cx + 44 * math.cos(r), y + 32 + 44 * math.sin(r))], fill=RED, width=3)
        d.arc([x + 8, gy - 26, x + w - 8, gy + 22], 180, 360, fill=RED, width=3)
    elif kind == "flood":
        d.rectangle([x, gy - 14, x + w, y + h], fill=SEA)
        d.polygon([(x + 16, gy - 12), (cx, gy - h // 2), (x + w - 16, gy - 12)], fill=(120, 140, 110))
        for i in range(4):
            wy = gy - 4 + i * 7
            d.arc([x + 10 + i * 14, wy, x + 60 + i * 14, wy + 12], 0, 180, fill=PAPER, width=2)
    elif kind == "euro":
        d.ellipse([cx - 30, cy - 34, cx + 30, cy + 34], fill=AMBER, outline=INK, width=2)
        d.text((cx - 13, cy - 24), "€", font=font(44, True), fill=INK)
    elif kind == "elephant":
        d.ellipse([cx - 38, cy - 16, cx + 22, cy + 24], fill=(128, 132, 142))
        d.ellipse([cx + 12, cy - 24, cx + 44, cy + 12], fill=(128, 132, 142))
        d.arc([cx + 30, cy - 2, cx + 52, cy + 34], 300, 120, fill=(110, 114, 124), width=6)
        for lx in (cx - 28, cx + 6):
            d.rectangle([lx, min(cy + 18, gy - 4), lx + 9, gy], fill=(110, 114, 124))
    elif kind == "leaf":
        d.polygon([(cx, y + 8), (cx + 30, cy), (cx, gy), (cx - 30, cy)], fill=TEAL)
        d.line([(cx, y + 10), (cx, gy)], fill=PAPER, width=3)
        d.line([(cx, cy), (cx + 20, cy - 14)], fill=PAPER, width=2)
        d.line([(cx, cy + 12), (cx - 20, cy - 2)], fill=PAPER, width=2)
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)

PINS = [  # story no, map x%, y%
 ("1", 55, 27), ("2", 62, 43), ("3", 23, 37), ("4", 55, 41), ("5", 58, 46),
 ("6", 59, 37), ("7", 14, 29), ("8", 68, 47), ("9", 44, 66), ("10", 71, 41),
 ("11", 48, 29), ("12", 53, 71), ("13", 17, 19),
]

def world_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 168, 200), outline=LINE)
    land = (168, 196, 158)
    blobs = [
        [(4, 20), (20, 10), (32, 18), (30, 38), (19, 47), (9, 40), (4, 30)],   # N America
        [(21, 53), (30, 55), (28, 75), (23, 88), (18, 65)],                    # S America
        [(44, 21), (56, 14), (61, 26), (52, 37), (45, 32)],                    # Europe
        [(45, 41), (58, 39), (62, 57), (54, 80), (48, 63), (44, 51)],          # Africa
        [(59, 17), (84, 10), (95, 25), (86, 43), (72, 51), (62, 35)],          # Asia
        [(80, 63), (92, 61), (94, 75), (83, 79)],                              # Oceania
    ]
    for b in blobs:
        d.polygon([(x + px * w / 100, y + py * h / 100) for px, py in b],
                  fill=land, outline=(120, 150, 116))
    for no, px, py in PINS:
        cx, cy = x + px * w / 100, y + py * h / 100
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=RED, outline=PAPER, width=2)
        f = font(12, True)
        d.text((cx - d.textlength(no, font=f) / 2, cy - 7), no, font=f, fill=PAPER)

def badge(d, x, y, no, fill=RED):
    d.ellipse([x, y, x + 24, y + 24], fill=fill)
    f = font(14, True)
    d.text((x + 12 - d.textlength(no, font=f) / 2, y + 4), no, font=f, fill=PAPER)

def render(path):
    img = Image.new("RGB", (W, H), (233, 224, 200))
    d = ImageDraw.Draw(img)
    # ---- right rail ----
    RX = 860
    d.rectangle([RX, 0, W, H], fill=RAIL)
    d.rectangle([RX - 6, 0, RX, H], fill=AMBER)
    d.text((RX + 18, 22), "THURSDAY", font=font(19, True), fill=AMBER)
    d.text((RX + 16, 48), "3 DEC", font=font(38, True, serif=True), fill=PAPER)
    d.text((RX + 18, 102), "2026", font=font(30, True, serif=True), fill=PAPER)
    d.line([(RX + 18, 146), (RX + 146, 146)], fill=AMBER, width=3)
    y = 160
    for big, small in (("45", "STORIES"), ("13", "SCENES"), ("13", "MAP PINS"), ("8", "REGIONS")):
        d.text((RX + 18, y), big, font=font(34, True), fill=PAPER)
        d.text((RX + 76, y + 14), small, font=font(13, True), fill=(178, 196, 220))
        y += 52
    d.line([(RX + 18, y + 2), (RX + 146, y + 2)], fill=(70, 96, 132), width=2)
    y += 14
    d.text((RX + 18, y), "DAY IN UTC", font=font(13, True), fill=AMBER); y += 24
    for t, lab in (("00", "Kyiv strikes"), ("06", "Hormuz claim"), ("09", "El Nino record"),
                   ("13", "Encryption"), ("16", "Crypto < $2tn"), ("19", "Gaza force"),
                   ("22", "Senate grill")):
        d.ellipse([RX + 18, y + 4, RX + 26, y + 12], fill=AMBER)
        d.text((RX + 34, y), t + ":00", font=font(12, True), fill=PAPER)
        d.text((RX + 34, y + 15), lab, font=font(11), fill=(178, 196, 220))
        y += 36
    d.line([(RX + 18, y + 4), (RX + 146, y + 4)], fill=(70, 96, 132), width=2)
    text_block(d, RX + 18, y + 14, "ONE DAY · ONE PAGE · EVERY STORY DATED, SOURCED AND NUMBERED",
               font(12, True), PAPER, 128, 17)
    d.text((RX + 18, H - 34), "No. 45 / 13 / 8", font=font(12, True), fill=AMBER)
    # ---- masthead ----
    mx = 16
    d.rectangle([0, 0, 854, 94], fill=RAIL)
    d.text((mx, 14), "THE WORLD IN ONE DAY", font=font(43, True, serif=True), fill=PAPER)
    d.text((mx + 2, 66), "45 dated stories · 13 illustrated scenes · 13 map pins · claims labelled",
           font=font(15, True), fill=AMBER)
    d.line([(0, 94), (854, 94)], fill=AMBER, width=3)
    # ---- leads ----
    lx, ly, lw, gap = mx, 100, 262, 12
    for i, (no, tag, head, deck, src, kind) in enumerate(LEADS):
        x = lx + i * (lw + gap)
        d.rectangle([x, ly, x + lw, ly + 216], fill=PAPER, outline=LINE)
        scene(d, kind, x + 8, ly + 8, lw - 16, 80)
        badge(d, x + 8, ly + 94, no)
        d.text((x + 40, ly + 98), tag, font=font(12, True), fill=TEAL)
        yy = text_block(d, x + 10, ly + 122, head, font(20, True, serif=True), INK, lw - 20, 23, 2)
        yy = text_block(d, x + 10, yy + 1, deck, font(11), (52, 58, 70), lw - 20, 13.5, 2)
        d.text((x + 10, ly + 198), src, font=font(10.5, True), fill=GREY)
    # ---- card grid 5 x 2 ----
    gy0, cw, ch = 324, 158, 124
    for i, (no, tag, head, deck, src, kind) in enumerate(CARDS):
        x = mx + (i % 5) * (cw + 10); y = gy0 + (i // 5) * (ch + 8)
        d.rectangle([x, y, x + cw, y + ch], fill=PAPER, outline=LINE)
        scene(d, kind, x + 6, y + 6, cw - 12, 36)
        badge(d, x + 6, y + 46, no, TEAL)
        d.text((x + 36, y + 50), tag, font=font(9.5, True), fill=TEAL)
        yy = text_block(d, x + 8, y + 72, head, font(13.5, True), INK, cw - 16, 15, 2)
        text_block(d, x + 8, yy + 1, deck, font(10), (52, 58, 70), cw - 16, 11.5, 2)
    # ---- map band ----
    my = 588
    d.text((mx, my), "WHERE IT HAPPENED — pins match story numbers 1–13", font=font(14, True), fill=INK)
    world_map(d, mx, my + 20, 540, 104)
    rx = mx + 556
    d.rectangle([rx, my + 20, 838, my + 124], fill=(238, 231, 214), outline=LINE)
    d.text((rx + 12, my + 28), "READ THE PAGE", font=font(13, True), fill=RED)
    text_block(d, rx + 12, my + 48,
               "Red badge = lead story. Teal badge = card. Numbered list below completes "
               "the 45. CLAIM means one side's account, not verified fact.",
               font(11.5), INK, 838 - rx - 24, 15)
    # ---- also list ----
    ay = 714
    d.rectangle([mx - 6, ay - 6, 844, 948], fill=(226, 232, 238))
    d.text((mx, ay), "ALSO ON THURSDAY — STORIES 14–45", font=font(14, True), fill=INK)
    d.line([(mx, ay + 19), (838, ay + 19)], fill=LINE, width=2)
    colw = (838 - mx - 16) // 2
    for i, (no, tag, head, src) in enumerate(ALSO):
        x = mx + (i // 16) * (colw + 16); y = ay + 24 + (i % 16) * 13.2
        d.text((x, y), no, font=font(10.5, True), fill=RED)
        d.text((x + 24, y + 1), tag, font=font(8.5, True), fill=TEAL)
        hf, sf = font(10.5), font(8.5, True)
        avail = colw - 84 - d.textlength(src, font=sf) - 8
        while head and d.textlength(head, font=hf) > avail:
            head = head[:-1]
        d.text((x + 84, y), head, font=hf, fill=INK)
        d.text((x + colw - d.textlength(src, font=sf), y + 1), src, font=sf, fill=GREY)
    # ---- footer ----
    fy = 954
    d.rectangle([mx, fy, 838, H - 12], fill=AMBER)
    text_block(d, mx + 14, fy + 7, DATE_CHECK, font(11, True), INK, 838 - mx - 28, 14, 2)
    d.text((mx + 14, H - 26), "Sources: Reuters · BBC · AP · WMO · EC · CNBC · SCMP · Al Jazeera — Thu 3 Dec 2026",
           font=font(10.5), fill=(70, 52, 20))
    img.save(path, optimize=True)
    return path

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    print(render(out))
