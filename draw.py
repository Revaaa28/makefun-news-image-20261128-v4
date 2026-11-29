#!/usr/bin/env python3
"""Draws entry.png for news-image-20261128 v4 (2048x2048 -> 1024x1024).

Structure follows the edition's rank-1 grammar: one hero (Taiwan with a
22-square seat chart) + world map as the third column, twelve uniform
numbered scene-cards, a light stat strip, ALSO 14-39, DATE CHECK strip,
HOW SURE footer. Pure PIL, deterministic: no randomness, no clock.
"""
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor (design at 2048, ship 1024)
W = H = 1024 * S

FD = "/usr/share/fonts/truetype/dejavu/"
FL = "/usr/share/fonts/truetype/liberation/"


def F(name, size):
    return ImageFont.truetype(FD + name, size)


def FLF(name, size):
    return ImageFont.truetype(FL + name, size)


SANS = "DejaVuSans.ttf"
SANSB = "DejaVuSans-Bold.ttf"
SERIFB = "LiberationSerif-Bold.ttf"
SERIFI = "LiberationSerif-Italic.ttf"

BG = (247, 243, 232)
PAPER = (252, 250, 243)
NAVY = (22, 38, 64)
NAVY2 = (34, 54, 88)
INK = (32, 32, 32)
MUTE = (96, 96, 96)
RED = (176, 42, 34)
GOLD = (206, 152, 52)
KMT = (33, 78, 158)
DPP = (28, 138, 78)
GREY = (148, 148, 148)
LINE = (198, 190, 168)
STAT_BG = (238, 232, 210)
MAP_BG = (216, 233, 244)
LAND = (228, 218, 178)
CHIP_COLORS = {
    "OFFICIAL": (22, 38, 64),
    "CONFIRMED": (22, 118, 88),
    "REPORTED": (198, 116, 26),
    "CLAIM": (176, 42, 34),
}

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def tw(text, font):
    return d.textlength(text, font=font)


def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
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


def pill(x, y, text, fill, fg=(255, 255, 255), font=None, pad=12):
    font = font or F(SANSB, 19)
    w_ = tw(text, font) + pad * 2
    d.rounded_rectangle([x, y, x + w_, y + 30], 15, fill=fill)
    d.text((x + pad, y + 4), text, font=font, fill=fg)
    return w_


def chip(x, y, name):
    return pill(x, y, name, CHIP_COLORS[name])


# ---------------------------------------------------------------- scenes
def scene_taiwan(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(198, 224, 240))
    # hills
    d.polygon([(x, y + h - 120), (x + 130, y + h - 210), (x + 260, y + h - 120)],
              fill=(140, 178, 130))
    d.polygon([(x + 180, y + h - 120), (x + 330, y + h - 235), (x + w_, y + h - 120)],
              fill=(116, 160, 112))
    # sea strip
    d.rectangle([x, y + h - 120, x + w_, y + h - 62], fill=(120, 178, 205))
    # ship silhouette
    sx, sy = x + w_ - 150, y + h - 108
    d.polygon([(sx, sy), (sx + 96, sy), (sx + 82, sy + 16), (sx + 12, sy + 16)],
              fill=NAVY)
    d.rectangle([sx + 30, sy - 14, sx + 58, sy], fill=NAVY)
    # Taipei 101: tapered stacked tower
    tx = x + 205
    base = y + h - 120
    for i in range(8):
        ww = 64 - i * 5
        d.polygon([(tx - ww // 2, base - i * 22), (tx + ww // 2, base - i * 22),
                   (tx + ww // 2 - 4, base - (i + 1) * 22),
                   (tx - ww // 2 + 4, base - (i + 1) * 22)], fill=(70, 96, 128))
    d.line([tx, base - 176, tx, base - 205], fill=(70, 96, 128), width=5)
    # planes
    for (px, py, s) in [(x + 40, y + 26, 1), (x + 120, y + 52, 0), (x + 330, y + 30, 1)]:
        d.polygon([(px, py), (px + 34, py + 8), (px, py + 16), (px + 8, py + 8)],
                  fill=(90, 100, 110))
    # ballot box
    bx, by = x + 26, y + h - 205
    d.rectangle([bx, by, bx + 118, by + 76], fill=(240, 240, 240), outline=NAVY, width=3)
    d.rectangle([bx + 14, by - 26, bx + 104, by + 8], fill=(255, 255, 255),
                outline=NAVY, width=3)
    d.text((bx + 40, by - 30), "✓", font=F(SANSB, 34), fill=RED)
    d.text((bx + 22, by + 46), "VOTE", font=F(SANSB, 22), fill=NAVY)
    # caption band
    d.rectangle([x, y + h - 62, x + w_, y + h], fill=NAVY)
    cap = ("Taipei says 33 Chinese aircraft and 8 warships were near "
           "Taiwan in the 24 h to vote day")
    for i, ln in enumerate(wrap(cap, F(SANS, 20), w_ - 24)):
        d.text((x + 12, y + h - 56 + i * 26), ln, font=F(SANS, 20),
               fill=(240, 240, 240))


def scene_school(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(233, 226, 205))
    d.rectangle([x, y + h - 16, x + w_, y + h], fill=(168, 148, 112))
    bx, by = x + 56, y + h - 66
    d.rectangle([bx, by, bx + 200, by + 50], fill=(214, 188, 140))
    d.polygon([(bx - 12, by), (bx + 100, by - 30), (bx + 212, by)], fill=(150, 84, 60))
    for i in range(3):
        d.rectangle([bx + 20 + i * 62, by + 12, bx + 50 + i * 62, by + 32],
                    fill=(240, 240, 230))
    d.rectangle([bx + 86, by + 26, bx + 114, by + 50], fill=(110, 76, 50))
    # explosion burst
    cx, cy = x + w_ - 84, y + 40
    import math
    pts = []
    for i in range(16):
        r = 36 if i % 2 == 0 else 16
        a = math.pi * i / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(232, 126, 34))
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(250, 200, 60))


def scene_drones(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(24, 34, 58))
    # kremlin-ish tower
    tx, base = x + w_ - 110, y + h
    d.rectangle([tx - 28, base - 58, tx + 28, base], fill=(120, 50, 44))
    d.polygon([(tx - 35, base - 58), (tx, base - 82), (tx + 35, base - 58)],
              fill=(46, 110, 80))
    d.polygon([(tx, base - 96), (tx + 5, base - 86), (tx + 14, base - 85),
               (tx + 6, base - 79), (tx + 9, base - 69), (tx, base - 75),
               (tx - 9, base - 69), (tx - 6, base - 79), (tx - 14, base - 85),
               (tx - 5, base - 86)], fill=GOLD)
    # drones
    for (px, py) in [(x + 42, y + 26), (x + 130, y + 52), (x + 84, y + 84),
                     (x + 220, y + 30)]:
        d.line([px - 16, py - 10, px + 16, py + 10], fill=(200, 205, 215), width=4)
        d.line([px - 16, py + 10, px + 16, py - 10], fill=(200, 205, 215), width=4)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(200, 205, 215))
    d.rectangle([x, y + h - 20, x + w_, y + h], fill=(16, 24, 40))


def scene_ballot(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(206, 226, 242))
    bx, by = x + w_ // 2 - 84, y + h - 52
    d.rectangle([bx, by, bx + 168, by + 44], fill=(52, 96, 160))
    d.rectangle([bx + 28, by - 34, bx + 140, by + 6], fill=(255, 255, 255),
                outline=NAVY, width=3)
    d.text((bx + 62, by - 38), "✓", font=F(SANSB, 36), fill=RED)
    d.rectangle([bx + 54, by + 16, bx + 114, by + 23], fill=(240, 240, 240))


def scene_boat(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(168, 208, 228))
    d.rectangle([x, y + h - 40, x + w_, y + h], fill=(70, 140, 180))
    for i in range(6):
        d.arc([x + 20 + i * 74, y + h - 44, x + 84 + i * 74, y + h - 24],
              0, 180, fill=(230, 244, 250), width=4)
    bx, by = x + 96, y + h - 62
    d.polygon([(bx, by), (bx + 250, by), (bx + 218, by + 24), (bx + 28, by + 24)],
              fill=(150, 84, 60))
    d.line([bx + 120, by, bx + 120, by - 34], fill=(90, 60, 40), width=5)
    for i in range(5):
        fx = bx + 44 + i * 42
        d.ellipse([fx - 8, by - 26, fx + 8, by - 10], fill=(60, 60, 60))
        d.rectangle([fx - 7, by - 10, fx + 7, by], fill=(176, 42, 34) if i % 2 else (52, 96, 160))


def scene_wedding(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(238, 230, 214))
    cx, cy = x + w_ // 2, y + h // 2 + 6
    d.ellipse([cx - 74, cy - 52, cx + 6, cy + 28], outline=GOLD, width=10)
    d.ellipse([cx - 6, cy - 52, cx + 74, cy + 28], outline=GOLD, width=10)
    # jet silhouette
    jx, jy = x + w_ - 128, y + 18
    d.polygon([(jx, jy + 12), (jx + 62, jy), (jx + 84, jy + 12), (jx + 62, jy + 20),
               (jx + 30, jy + 18)], fill=(80, 80, 84))
    d.polygon([(jx + 6, jy + 2), (jx - 8, jy - 8), (jx + 2, jy + 14)], fill=(80, 80, 84))


def scene_columns(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(226, 220, 200))
    bx, base = x + w_ // 2, y + h - 22
    d.polygon([(bx - 130, y + 30), (bx, y + 6), (bx + 130, y + 30)], fill=(176, 160, 120))
    d.rectangle([bx - 130, y + 32, bx + 130, y + 44], fill=(160, 144, 106))
    for i in range(5):
        cx = bx - 104 + i * 52
        d.rectangle([cx, y + 48, cx + 18, base - 14], fill=(206, 192, 152))
    d.rectangle([bx - 138, base - 14, bx + 138, base], fill=(160, 144, 106))


def scene_quake(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(214, 226, 236))
    d.ellipse([x + w_ - 92, y + 14, x + w_ - 30, y + 76], fill=(246, 196, 70))
    base = y + h - 26
    heights = [38, 56, 46, 68, 52, 60, 42]
    bx = x + 26
    for i, bh in enumerate(heights):
        d.rectangle([bx, base - bh, bx + 52, base], fill=(96, 110, 128))
        bx += 60
    d.rectangle([x, base, x + w_, y + h], fill=(120, 110, 96))
    pts = [(x + 30, base), (x + 90, base + 12), (x + 140, base - 4),
           (x + 210, base + 14), (x + 280, base), (x + 350, base + 12),
           (x + 430, base + 2)]
    d.line(pts, fill=(40, 36, 30), width=5)


def scene_parade(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(198, 222, 238))
    cx, cy = x + w_ // 2, y + 66
    d.ellipse([cx - 62, cy - 48, cx + 62, cy + 76], fill=(226, 120, 60))
    d.ellipse([cx - 30, cy - 12, cx - 8, cy + 12], fill=(255, 255, 255))
    d.ellipse([cx + 10, cy - 12, cx + 32, cy + 12], fill=(255, 255, 255))
    d.arc([cx - 26, cy + 18, cx + 26, cy + 58], 10, 170, fill=(90, 50, 30), width=5)
    for i in range(5):
        sx = cx - 52 + i * 26
        d.line([cx, cy + 74, sx, y + h - 26], fill=(120, 120, 120), width=3)
        d.ellipse([sx - 7, y + h - 32, sx + 7, y + h - 18], fill=NAVY)


def scene_rig(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(176, 210, 228))
    d.rectangle([x, y + h - 30, x + w_, y + h], fill=(66, 130, 172))
    cx = x + w_ // 2
    deck = y + h - 40
    d.rectangle([cx - 108, deck, cx + 108, deck + 12], fill=(90, 96, 104))
    for lx in (cx - 90, cx + 82):
        d.line([lx, deck + 12, lx + 6, y + h - 4], fill=(90, 96, 104), width=6)
    d.polygon([(cx - 13, y + 10), (cx + 13, y + 10), (cx + 6, deck),
               (cx - 6, deck)], outline=(70, 76, 84), width=5)
    d.line([cx - 10, y + 30, cx + 10, y + 30], fill=(70, 76, 84), width=4)
    d.line([cx, y + 10, cx + 44, y + 28], fill=(70, 76, 84), width=4)
    d.rectangle([cx - 100, deck - 16, cx - 58, deck], fill=(120, 126, 134))


def scene_trophy(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(30, 92, 60))
    cx = x + w_ // 2
    d.polygon([(cx - 48, y + 8), (cx + 48, y + 8), (cx + 37, y + 58),
               (cx - 37, y + 58)], fill=GOLD)
    d.arc([cx - 84, y + 10, cx - 28, y + 54], 90, 300, fill=GOLD, width=8)
    d.arc([cx + 28, y + 10, cx + 84, y + 54], 240, 90, fill=GOLD, width=8)
    d.rectangle([cx - 9, y + 58, cx + 9, y + 74], fill=GOLD)
    d.rectangle([cx - 36, y + 74, cx + 36, y + 86], fill=(170, 128, 44))
    # ball
    d.ellipse([cx + 92, y + h - 46, cx + 132, y + h - 6], fill=(245, 245, 245),
              outline=(60, 60, 60), width=3)
    d.polygon([(cx + 112, y + h - 34), (cx + 105, y + h - 22), (cx + 119, y + h - 22)],
              fill=(40, 40, 40))


def scene_funeral(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(52, 56, 66))
    fx, fy = x + w_ // 2 - 52, y + 8
    d.rectangle([fx, fy, fx + 104, fy + 80], fill=(236, 230, 214))
    d.rectangle([fx + 6, fy + 6, fx + 98, fy + 74], outline=GOLD, width=4)
    d.ellipse([fx + 34, fy + 14, fx + 70, fy + 50], fill=(70, 66, 60))
    d.polygon([(fx + 18, fy + 74), (fx + 34, fy + 52), (fx + 70, fy + 52),
               (fx + 86, fy + 74)], fill=(70, 66, 60))
    for sx in (x + 44, x + w_ - 58):
        d.rectangle([sx, y + h - 52, sx + 12, y + h - 20], fill=(240, 236, 220))
        d.ellipse([sx - 3, y + h - 66, sx + 15, y + h - 50], fill=(250, 190, 70))


def scene_station(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(16, 22, 44))
    for (sx, sy) in [(40, 24), (120, 60), (300, 20), (420, 52), (200, 14), (360, 84)]:
        d.ellipse([x + sx, y + sy, x + sx + 5, y + sy + 5], fill=(240, 240, 240))
    cx, cy = x + w_ // 2, y + h // 2
    d.line([cx - 170, cy, cx + 170, cy], fill=(200, 200, 205), width=7)
    for px in (cx - 168, cx + 96):
        for r in range(3):
            for c in range(3):
                d.rectangle([px + c * 24, cy - 26 + r * 18, px + 20 + c * 24,
                             cy - 12 + r * 18], fill=(64, 110, 190))
    d.rectangle([cx - 52, cy - 20, cx + 52, cy + 20], fill=(220, 222, 226))
    d.polygon([(cx + 52, cy - 14), (cx + 84, cy), (cx + 52, cy + 14)],
              fill=(190, 192, 198))
    d.rectangle([cx - 74, cy - 12, cx - 52, cy + 12], fill=(190, 192, 198))


SCENES = {
    "taiwan": scene_taiwan, "school": scene_school, "drones": scene_drones,
    "ballot": scene_ballot, "boat": scene_boat, "wedding": scene_wedding,
    "columns": scene_columns, "quake": scene_quake, "parade": scene_parade,
    "rig": scene_rig, "trophy": scene_trophy, "funeral": scene_funeral,
    "station": scene_station,
}

MX = 34
CW = W - 2 * MX  # 1980

# ---------------------------------------------------------------- header
d.rectangle([0, 0, W, 46], fill=NAVY)
d.text((MX, 10), "THE WORLD IN ONE DAY", font=F(SANSB, 22), fill=(255, 255, 255))
hdr = ("39 STORIES · 12 REGIONS · 18 FIELDS · 13 DRAWN SCENES · ALL HAPPENED "
       "OR FIRST REPORTED ON SAT 28 NOV 2026")
d.text((W - MX - tw(hdr, F(SANSB, 20)), 11), hdr, font=F(SANSB, 20),
       fill=(240, 220, 170))

# masthead
mh = "Saturday 28 November 2026"
fs = 118
while tw(mh, FLF(SERIFB, fs)) > CW - 40:
    fs -= 4
d.text(((W - tw(mh, FLF(SERIFB, fs))) / 2, 52), mh, font=FLF(SERIFB, fs), fill=NAVY)
strap = ("Taiwan and Victoria vote, a blast beside an Afghan school kills 10, "
         "Russia claims 1,246 drones downed")
d.text(((W - tw(strap, FLF(SERIFI, 30))) / 2, 168), strap, font=FLF(SERIFI, 30),
       fill=RED)

# region chips
regions = [("EUROPE", 4), ("RUS/UKR", 4), ("MIDDLE EAST", 7), ("AFRICA", 2),
           ("S. ASIA", 3), ("E. ASIA", 3), ("SE ASIA", 4), ("OCEANIA", 2),
           ("N. AMERICA", 4), ("LATIN AM.", 4), ("S. ATLANTIC", 1), ("ORBIT", 1)]
rf = F(SANSB, 19)
labels = [f"{n} {c}" for n, c in regions]
total = sum(tw(t, rf) + 34 for t in labels)
gap = (CW - total) / (len(labels) - 1)
cx = MX
for t in labels:
    w_ = tw(t, rf) + 34
    d.rounded_rectangle([cx, 206, cx + w_, 238], 8, fill=(255, 255, 255),
                        outline=LINE, width=2)
    d.ellipse([cx + 10, 217, cx + 20, 227], fill=RED)
    d.text((cx + 26, 212), t, font=rf, fill=NAVY)
    cx += w_ + gap

# timeline
d.rectangle([MX, 246, MX + CW, 294], fill=NAVY)
d.text((MX + 16, 258), "SATURDAY IN UTC", font=F(SANSB, 20), fill=GOLD)
stops = [("≈05:30", "Kunar blast"), ("08:00", "Taiwan polls close"),
         ("09:30", "Victoria concession"), ("13:30", "Macy's parade"),
         ("17:30", "LA quake"), ("20:00", "Libertadores kick-off")]
sx = MX + 330
seg = (CW - 346) / len(stops)
for i, (tm, lb) in enumerate(stops):
    x0 = sx + i * seg
    d.text((x0, 258), tm, font=F(SANSB, 21), fill=(255, 255, 255))
    d.text((x0 + tw(tm, F(SANSB, 21)) + 8, 259), lb, font=F(SANS, 19),
           fill=(205, 214, 230))

# ---------------------------------------------------------------- hero row
HY, HH = 302, 384
# hero scene
SCENES["taiwan"](MX, HY, 500, HH - 0)
d.rectangle([MX, HY, MX + 500, HY + HH], outline=LINE, width=2)
pill(MX + 12, HY + 12, "1", NAVY)
pill(MX + 62, HY + 12, "LOCAL VOTE", RED)

# hero text
HX = MX + 514
HW = 836
d.text((HX, HY + 2), "TAIPEI · EAST ASIA · ELECTION", font=F(SANSB, 23), fill=RED)
hl = "KMT keeps Taipei and 11 posts; DPP doubles to 10"
for i, ln in enumerate(wrap(hl, FLF(SERIFB, 55), HW)):
    d.text((HX, HY + 30 + i * 60), ln, font=FLF(SERIFB, 55), fill=INK)
sy = HY + 158
d.text((HX, sy), "22 CITIES AND COUNTIES · CEC COUNT", font=F(SANSB, 19), fill=MUTE)
sq = 28
for i in range(22):
    col = KMT if i < 11 else (GREY if i == 11 else DPP)
    d.rectangle([HX + i * (sq + 5), sy + 24, HX + i * (sq + 5) + sq, sy + 24 + sq],
                fill=col)
ly = sy + 60
lx = HX
for label, col in [("KMT 11", KMT), ("Indep. 1", GREY), ("DPP 10 (5 in 2022)", DPP)]:
    d.rectangle([lx, ly + 3, lx + 16, ly + 19], fill=col)
    d.text((lx + 22, ly), label, font=F(SANSB, 20), fill=INK)
    lx += 22 + tw(label, F(SANSB, 20)) + 26
# Chiang / Shen bar
by = ly + 28
barw = HW
d.rectangle([HX, by, HX + barw * 0.537, by + 32], fill=KMT)
d.rectangle([HX + barw * 0.537, by, HX + barw, by + 32], fill=DPP)
d.text((HX + 10, by + 5), "Chiang, KMT: 53.7%", font=F(SANSB, 20),
       fill=(255, 255, 255))
st = "Shen 45.7%"
d.text((HX + barw - tw(st, F(SANSB, 20)) - 10, by + 5), st, font=F(SANSB, 20),
       fill=(255, 255, 255))
body = ("The DPP takes Taichung from the KMT. Referendum YES 7,434,677 (62%) "
        "ends the nuclear-free policy.")
for i, ln in enumerate(wrap(body, F(SANS, 24), HW)):
    d.text((HX, by + 44 + i * 29), ln, font=F(SANS, 24), fill=INK)
src = "08:00 UTC polls close · Focus Taiwan/CNA · AP · Reuters"
d.text((HX, HY + HH - 28), src, font=F(SANS, 20), fill=MUTE)
chip(HX + HW - 128, HY + HH - 32, "CONFIRMED")

# ---------------------------------------------------------------- map
GX = MX + 514 + HW + 14
GW = MX + CW - GX  # 616
d.rectangle([GX, HY, GX + GW, HY + HH], fill=MAP_BG, outline=LINE, width=2)
d.text((GX + 14, HY + 10), "WHERE IT HAPPENED", font=F(SANSB, 21), fill=NAVY)
d.text((GX + 14, HY + 38), "pins = picture numbers", font=F(SANS, 19), fill=MUTE)
MAPY, MAPH = HY + 66, 218


def proj(lon, lat):
    return (GX + (lon + 180) / 360 * GW, MAPY + (80 - lat) / 130 * MAPH)


def poly(pts):
    d.polygon([proj(lon, lat) for lon, lat in pts], fill=LAND)


poly([(-168, 66), (-140, 70), (-120, 72), (-100, 73), (-88, 70), (-82, 72),
      (-76, 68), (-66, 62), (-56, 52), (-64, 46), (-70, 43), (-74, 40),
      (-76, 36), (-80, 32), (-81, 26), (-85, 21), (-90, 20), (-96, 17),
      (-100, 14), (-104, 19), (-108, 23), (-112, 28), (-118, 33),
      (-123, 39), (-124, 47), (-131, 55), (-146, 61), (-158, 58), (-168, 66)])
poly([(-79, 9), (-72, 11), (-63, 10), (-55, 6), (-50, 0), (-44, -3),
      (-35, -8), (-40, -15), (-48, -22), (-55, -30), (-58, -35), (-63, -39),
      (-66, -43), (-68, -49), (-70, -53), (-73, -50), (-73, -43),
      (-73, -36), (-70, -29), (-70, -21), (-75, -15), (-78, -9),
      (-80, -4), (-80, 1), (-78, 4), (-79, 9)])
poly([(-17, 15), (-11, 28), (-6, 33), (-1, 35), (8, 37), (11, 34),
      (19, 32), (28, 31), (33, 30), (36, 26), (39, 21), (43, 12),
      (49, 11), (51, 12), (47, 4), (41, -3), (40, -11), (38, -19),
      (36, -26), (32, -29), (27, -33), (20, -35), (18, -33), (15, -27),
      (13, -19), (12, -12), (9, -5), (9, 3), (-4, 5), (-9, 5), (-14, 8),
      (-17, 12), (-17, 15)])
poly([(-9, 43), (-9, 48), (-3, 49), (1, 51), (6, 53), (8, 56), (13, 56),
      (19, 56), (22, 59), (27, 61), (31, 68), (44, 68), (58, 69),
      (74, 72), (90, 75), (104, 77), (118, 73), (132, 71), (148, 70),
      (160, 67), (172, 66), (178, 65), (177, 62), (163, 60), (159, 53),
      (151, 46), (143, 43), (141, 39), (136, 35), (131, 33), (127, 34),
      (122, 31), (121, 27), (117, 25), (110, 21), (109, 16), (107, 10),
      (104, 7), (101, 8), (99, 13), (95, 17), (92, 17), (89, 22),
      (86, 20), (81, 15), (78, 8), (76, 11), (73, 17), (69, 22),
      (64, 25), (59, 25), (53, 26), (50, 29), (55, 24), (59, 23),
      (58, 21), (54, 17), (50, 14), (44, 12), (43, 13), (41, 17),
      (38, 21), (35, 26), (34, 29), (36, 32), (36, 36), (32, 36),
      (28, 37), (23, 36), (19, 40), (15, 38), (12, 39), (10, 44),
      (7, 44), (4, 43), (1, 40), (-2, 37), (-7, 37), (-9, 38), (-9, 43)])
for (lon, lat, rx, ry) in [(104, 2, 13, 6), (112, -3, 15, 6), (120, -2, 13, 6),
                           (128, -1, 12, 6), (136, -3, 12, 6), (143, -5, 12, 6),
                           (130, 32, 6, 8), (134, 35, 6, 8), (139, 38, 6, 9),
                           (141, 42, 6, 9), (-3, 54, 7, 10), (47, -19, 7, 13),
                           (172, -42, 6, 11), (167, -46, 5, 8)]:
    px, py = proj(lon, lat)
    d.ellipse([px - rx, py - ry, px + rx, py + ry], fill=LAND)
poly([(113, -22), (114, -30), (116, -34), (120, -34), (126, -32),
      (131, -32), (134, -33), (137, -35), (140, -38), (145, -38),
      (149, -37), (153, -31), (153, -26), (150, -22), (146, -19),
      (142, -17), (142, -11), (140, -14), (136, -12), (133, -12),
      (130, -13), (125, -15), (121, -18), (116, -20), (113, -22)])

PINS = [(1, 121, 25), (2, 71, 35), (3, 38, 56), (4, 145, -38), (5, 25, 35),
        (6, 97, 20), (7, 35, 32), (8, -118, 34), (9, -74, 41), (10, -59, -52),
        (11, -56, -35), (12, 27, -33), (13, 152, 56)]
for n, lon, lat in PINS:
    px, py = proj(lon, lat)
    d.ellipse([px - 15, py - 15, px + 15, py + 15], fill=(255, 255, 255),
              outline=RED, width=3)
    t = str(n)
    d.text((px - tw(t, F(SANSB, 19)) / 2, py - 11), t, font=F(SANSB, 19), fill=RED)
leg = ("1 Taipei · 2 Kunar · 3 Moscow · 4 Melbourne · 5 Crete · 6 Moe Bye\n"
       "7 Jerusalem · 8 Los Angeles · 9 New York · 10 Falklands\n"
       "11 Montevideo · 12 Eastern Cape · 13 orbit")
for i, ln in enumerate(leg.split("\n")):
    d.text((GX + 14, HY + 292 + i * 26), ln, font=F(SANS, 19), fill=INK)

# ---------------------------------------------------------------- stat strip
SY = HY + HH + 10
stats = [("1,246", "drones downed — Russia's claim"),
         ("61.99%", "Taiwan votes YES to nuclear power"),
         ("M6.7", "deep Kamchatka quake, no damage"),
         ("7,434,677", "YES votes, Taiwan referendum"),
         ("10 / 110", "killed / hurt at the Kunar school"),
         ("34.52%", "Algeria local-election turnout")]
sw_ = (CW - 5 * 12) / 6
for i, (num, lab) in enumerate(stats):
    x0 = MX + i * (sw_ + 12)
    d.rectangle([x0, SY, x0 + sw_, SY + 88], fill=STAT_BG, outline=LINE, width=2)
    d.text((x0 + (sw_ - tw(num, FLF(SERIFB, 42))) / 2, SY + 4), num,
           font=FLF(SERIFB, 42), fill=NAVY)
    for j, ln in enumerate(wrap(lab, F(SANS, 17), sw_ - 16)):
        d.text((x0 + (sw_ - tw(ln, F(SANS, 17))) / 2, SY + 50 + j * 18), ln,
               font=F(SANS, 17), fill=MUTE)

# ---------------------------------------------------------------- cards
CARDS = [
    (2, "SCHOOL BLAST", "CONFIRMED", "SOUTH ASIA · Asadabad, Kunar",
     "Blast beside an Afghan school kills 10",
     "10 dead, 110 hurt", " — Interior Ministry count. Explosives store blew "
     "up, officials say. ≈05:30 UTC · Al Jazeera · UPI · AFP.", "school"),
    (3, "DRONE CLAIM", "CLAIM", "EUROPE · Moscow",
     "Russia says it downed 1,246 Ukrainian drones",
     "1,246", " overnight, defence ministry says. Unverified; 400+ aimed "
     "at Moscow. ≈05:00 UTC · Reuters · Globe and Mail.", "drones"),
    (4, "LABOR OUT", "CONFIRMED", "OCEANIA · Melbourne",
     "Victoria's Coalition ends 12 years of Labor rule",
     "12 years", " of Labor government end. Labor concedes; Wilson to be "
     "premier; Carroll loses his seat. 09:30 UTC · ABC · AAP.", "ballot"),
    (5, "SEA RESCUES", "CONFIRMED", "EUROPE · Crete, Greece",
     "About 1,000 migrants reach Crete in one day",
     "About 1,000", " landed in a day, coast guard says; 2 dead, 41 "
     "rescued off Gavdos islet. Sat · Reuters · AP.", "boat"),
    (6, "WEDDING HIT", "REPORTED", "SE ASIA · Moe Bye",
     "Myanmar wedding air strike: 21 dead",
     "21 dead", " incl. 5 children, rights group says. Army bombs, "
     "witnesses told AFP. Sat afternoon · AFP · Al Jazeera.", "wedding"),
    (7, "UNITY OFFER", "CONFIRMED", "MIDDLE EAST · Jerusalem",
     "Netanyahu offers rival Eisenkot first turn as PM",
     "Rotation", " deal offered; no answer yet. Eisenkot holds the "
     "mandate to 6 Dec. Sat eve · Times of Israel · Haaretz.", "columns"),
    (8, "M5.0 QUAKE", "CONFIRMED", "N. AMERICA · Los Angeles",
     "M5.0 quake shakes Los Angeles; no injuries",
     "M5.0", ", strongest there in 12 years, USGS. Off Manhattan Beach; "
     "40+ aftershocks. 17:30 UTC · USGS · NBC · CBS LA.", "quake"),
    (9, "100TH PARADE", "CONFIRMED", "N. AMERICA · New York",
     "Macy's 100th parade marches, 2 days late",
     "First", " weather postponement in its history; 100 balloons step "
     "off 2 days after Thursday. 13:30 UTC · CBS NY · ABC · CNN.", "parade"),
    (10, "SEA COURT", "OFFICIAL", "S. ATLANTIC · Falklands",
     "Sea court rejects Argentina bid to halt Falklands oil",
     "18–3", " vote of judges, ITLOS, Hamburg. Sea Lion oil drilling "
     "can go ahead. Sat · CNN · BBC.", "rig"),
    (11, "FINAL", "OFFICIAL", "LATIN AMERICA · Montevideo",
     "Palmeiras beat Estudiantes 1–0 to win the Libertadores",
     "4th title", " — Ramón Sosa header, minute 52. Final ends 1–0. "
     "20:00 UTC kick-off · FIFA.com · Reuters.", "trophy"),
    (12, "STATE FUNERAL", "OFFICIAL", "AFRICA · Eastern Cape",
     "South Africa buries Phumzile Mlambo-Ngcuka",
     "Aged 71", ", first woman deputy president. Died 20 Nov; Ramaphosa "
     "gives the eulogy. 09:00 local · SAnews · Presidency.", "funeral"),
    (13, "CREW HANDOVER", "OFFICIAL", "SPACE · Tiangong",
     "China's space station crews hand over",
     "Going home:", " Pakistan's Zeeshan Ali, first foreign guest, "
     "returns on Shenzhou-23. Sat · CMSA via Xinhua.", "station"),
]

CY = SY + 100
CHH, CHGAP = 258, 12
cardw = (CW - 3 * CHGAP) / 4
for idx, (num, tag, chp, kicker, head, lead, rest, scene) in enumerate(CARDS):
    r, c = divmod(idx, 4)
    x0 = MX + c * (cardw + CHGAP)
    y0 = CY + r * (CHH + CHGAP)
    d.rectangle([x0, y0, x0 + cardw, y0 + CHH], fill=PAPER, outline=LINE, width=2)
    SCENES[scene](x0 + 3, y0 + 3, cardw - 6, 96)
    pill(x0 + 10, y0 + 10, str(num), NAVY)
    chip(x0 + 58, y0 + 10, chp)
    tw_ = tw(tag, F(SANSB, 18)) + 20
    d.rectangle([x0 + cardw - tw_ - 10, y0 + 10, x0 + cardw - 10, y0 + 40],
                fill=NAVY)
    d.text((x0 + cardw - tw_ , y0 + 15), tag, font=F(SANSB, 18),
           fill=(255, 255, 255))
    d.text((x0 + 12, y0 + 104), kicker, font=F(SANSB, 19), fill=RED)
    for i, ln in enumerate(wrap(head, F(SANSB, 28), cardw - 24)):
        d.text((x0 + 12, y0 + 128 + i * 31), ln, font=F(SANSB, 28), fill=INK)
    # body: bold red lead + regular rest, wrapped as one flow
    words = [(lead, True)] + [(w_, False) for w_ in rest.split()]
    lines, cur, curw = [], [], 0
    bf, nf = F(SANSB, 20), F(SANS, 20)
    for w_, b in words:
        ww = tw(w_ + " ", bf if b else nf)
        if curw + ww > cardw - 24 and cur:
            lines.append(cur)
            cur, curw = [], 0
        cur.append((w_, b))
        curw += ww
    if cur:
        lines.append(cur)
    for i, line in enumerate(lines[:3]):
        xx = x0 + 12
        for w_, b in line:
            d.text((xx, y0 + 192 + i * 20), w_, font=bf if b else nf,
                   fill=RED if b else INK)
            xx += tw(w_ + " ", bf if b else nf)

# ---------------------------------------------------------------- ALSO
AY = CY + 3 * CHH + 2 * CHGAP + 12
d.text((MX, AY), "ALSO ON SATURDAY 28 NOVEMBER", font=F(SANSB, 23), fill=NAVY)
d.text((MX + tw("ALSO ON SATURDAY 28 NOVEMBER", F(SANSB, 23)) + 14, AY + 3),
       "26 more stories, each with its source", font=F(SANS, 20), fill=MUTE)
ALSO = [
    "Kamchatka — Deep M6.7 quake, no damage (USGS)",
    "Algiers — Algeria holds local elections; turnout 34.52% (APS)",
    "Tbilisi — Thousands rally for the EU in Tbilisi (JAMnews)",
    "Lusail — Russell takes Qatar GP pole, 1:21.695 (The Race)",
    "Magway — School strike toll passes 30; struck Thu, first reported Sat (Reuters)",
    "Kyiv — 162 drones launched at Ukraine; 141 downed by 08:00 (Ukrinform)",
    "Honduras — Bus crash kills at least 8 (La Prensa)",
    "Karachi — Wednesday's collapse toll rises to 11 (Dawn)",
    "Seoul — Korea Post breach: 113,855 customers' details viewed (Yonhap)",
    "Kuching — Sarawak nominations close; 29 seats unopposed (Bernama)",
    "Paris — 44,500 march across France, ministry says (Reuters)",
    "Riyadh — Saudi downs Houthi missile; Sanaa strikes hurt 13 (Reuters)",
    "Kerch — Ukraine hits Kerch bridge again; traffic halted (BBC)",
    "Christchurch — NZ 356 all out; India 116/6 at stumps (Reuters)",
    "Balhaf — Armed group boards ship 64 nm SW of Balhaf, 06:30 GMT (Reuters)",
    "New Delhi — India report warns inflation may pick up (Reuters)",
    "Manila — Senate wraps ₱7.2tn budget; inflation 7.2–8.2% (GMA)",
    "Iowa — EPA: negligible contamination after detonation (Reuters)",
    "Beirut — PM: France drafting UN move to extend UNIFIL (AP)",
    "Madrid — Spain's reflection day; election votes Sunday (Le Monde)",
    "Tehran — Singer and 4 crew given 74 lashes each (Reuters)",
    "Vraem, Peru — Mi-17 crash: 8 dead, 1 survivor (AFP)",
    "Washington — Top court to hear Connecticut gun case Wed (Reuters)",
    "Port-au-Prince — Gangs still hold 80%+ of the capital (Reuters)",
    "Tokyo — Inflation quickens to 2.8%, official figures (Official)",
    "Taiz — Cinema strike kills at least 11; blame traded (AP)",
]
colw = (CW - 2 * 24) / 3
af = F(SANS, 20)
afb = F(SANSB, 20)
for i, item in enumerate(ALSO):
    col, row = divmod(i, 9) if i < 18 else (2, i - 18)
    if i >= 18:
        col, row = 2, i - 18
    else:
        col, row = divmod(i, 9)
    x0 = MX + col * (colw + 24)
    y0 = AY + 34 + row * 26
    num = str(14 + i)
    d.text((x0, y0), num, font=afb, fill=RED)
    txt = item
    size = 20
    while tw(txt, F(SANS, size)) > colw - 44 and size > 15:
        size -= 1
    d.text((x0 + 40, y0), txt, font=F(SANS, size), fill=INK)

# ---------------------------------------------------------------- date check
DY = AY + 34 + 9 * 26 + 12
d.rectangle([MX, DY, MX + CW, DY + 56], fill=(250, 238, 234), outline=RED, width=3)
dc = ("Other days' news, left out: Uganda Ebola trial (Fri 27) · Black Friday "
      "(Fri 27) · US bank failure (Fri 27) · Nizhyn strike (Fri 27) · Kenya cult "
      "verdict (Fri 27) · German budget (Fri 27) · MSF Gaza strike (Fri 27) · "
      "Kuwait drone strike (Thu 26) · Pacific Archer (Thu 26) · COP31 collapse "
      "(Sun 22) · Spain votes (Sun 29)")
d.text((MX + 14, DY + 8), "DATE CHECK", font=F(SANSB, 20), fill=RED)
for i, ln in enumerate(wrap(dc, F(SANS, 19), CW - 170)):
    d.text((MX + 158, DY + 8 + i * 24), ln, font=F(SANS, 19), fill=INK)

# ---------------------------------------------------------------- footer
FY = DY + 66
defs = [("OFFICIAL", "an authority's word"), ("CONFIRMED", "2+ outlets"),
        ("REPORTED", "witnesses or one outlet"), ("CLAIM", "one side, unverified")]
fx = MX
for name, dfn in defs:
    fx += chip(fx, FY, name) + 8
    d.text((fx, FY + 5), dfn, font=F(SANS, 19), fill=INK)
    fx += tw(dfn, F(SANS, 19)) + 30
note = "≈ approx. time · no market moves on a Saturday · all art drawn"
d.text((MX + CW - tw(note, F(SANS, 19)), FY + 5), note, font=F(SANS, 19), fill=MUTE)
srcs = ("Sources: Reuters · AP · BBC · AFP · Al Jazeera · CNA/Focus Taiwan · CEC · "
        "USGS · ITLOS · FIFA · CMSA/Xinhua · SAnews · APS · ABC · Ukrinform · "
        "Yonhap · Bernama · GMA · Dawn · The Race · Le Monde")
d.text((MX, FY + 38), srcs, font=F(SANS, 18), fill=MUTE)

img.resize((1024, 1024), Image.LANCZOS).save("entry.png")
print("saved entry.png")
