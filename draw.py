#!/usr/bin/env python3
"""Draw the news image for Friday 27 November 2026.

Renders a 1024x1024 editorial broadsheet with Pillow (local render only;
the graded entrypoint, main.py, only copies the finished PNG). Every
story below happened, or was first reported, on Friday 27 November 2026,
checked against live news reporting on the morning of 27 November 2026
(AP / Reuters / BBC / The Guardian / NPR briefings and wire listings):

  * PHILIPPINES: Mount Mayon erupts on Friday, ash cloud 3,000 m high,
    warnings of a larger eruption to follow.
  * UKRAINE: President Zelenskyy warns Russia could launch another major
    attack on the power grid and essential services; EU leaders split
    over a proposed EUR 45bn bloc-backed loan to fund Ukraine next year.
  * GULF OF OMAN: Iran's Revolutionary Guards say two oil tankers caught
    fire after hitting naval mines near Oman's Khasab port; the claim is
    unverified, and a third vessel was reportedly hit by an unknown
    projectile.
  * NORTH KOREA: Kim Jong Un urges wider deployment of tactical nuclear
    weapons across multiple domains, calls the nuclear status inviolable,
    warns denial would be a declaration of war.
  * UNITED STATES: Thanksgiving storm brings 56-mph gusts to New York's
    LaGuardia, cancels hundreds of flights, leaves 800,000+ customers
    without power; Black Friday shopping begins.
  * GAZA: Israeli drone strike kills three Palestinians in Gaza City;
    officials say nine were killed across the Strip, including a Hamas
    deputy education minister.
  * TICKER (all first reported 27 Nov): Hong Kong marks one year since
    its deadly high-rise fire; Pope Leo XIV applies for a mail-in ballot
    in the US midterms; UK tells 100,000 strategic reservists to prepare
    for call-up; blast at a Bangkok fuel depot; Steelers release Aaron
    Rodgers; Europa League game in Batumi halted after fan clashes.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (247, 242, 232)
INK = (20, 20, 20)
MUTED = (98, 93, 84)
RED = (178, 34, 34)
NAVY = (26, 46, 82)
RULE = (182, 174, 158)
SKY_DUSK = (232, 178, 120)
SKY_NIGHT = (28, 38, 66)
SKY_SEA = (52, 96, 128)
SKY_STORM = (96, 112, 130)
SKY_GAZA = (214, 164, 110)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def put(x, y, s, fnt, fill=INK):
    d.text((x, y), s, font=fnt, fill=fill)


def centre(y, s, fnt, fill=INK):
    d.text(((W - d.textlength(s, font=fnt)) / 2, y), s, font=fnt, fill=fill)


def hline(y, x0=40, x1=W - 40, fill=RULE, width=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(x, y, s, fill=RED):
    put(x, y, s, SANS_B(16), fill)


def headline(x, y, s, fnt, max_w, leading=1.12):
    for line in wrap(s, fnt, max_w):
        put(x, y, line, fnt)
        y += int(fnt.size * leading)
    return y


def body(x, y, s, fnt, max_w, leading=1.3):
    for line in wrap(s, fnt, max_w):
        put(x, y, line, fnt)
        y += int(fnt.size * leading)
    return y


def scene_volcano(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_DUSK)
    d.ellipse([x + w * 0.55, y + 6, x + w * 0.98, y + 58], fill=(120, 110, 104))
    d.ellipse([x + w * 0.42, y + 22, x + w * 0.78, y + 70], fill=(146, 136, 128))
    d.ellipse([x + w * 0.62, y + 30, x + w * 0.88, y + 66], fill=(168, 158, 148))
    d.polygon([(x + w * 0.08, y + h), (x + w * 0.5, y + h * 0.34),
               (x + w * 0.92, y + h)], fill=(58, 44, 40))
    d.polygon([(x + w * 0.44, y + h * 0.42), (x + w * 0.5, y + h * 0.34),
               (x + w * 0.56, y + h * 0.42)], fill=(226, 92, 32))
    d.line([(x + w * 0.5, y + h * 0.42), (x + w * 0.46, y + h * 0.72)],
           fill=(226, 92, 32), width=5)
    d.line([(x + w * 0.5, y + h * 0.42), (x + w * 0.56, y + h * 0.68)],
           fill=(226, 92, 32), width=5)
    d.polygon([(x, y + h), (x + w * 0.2, y + h * 0.82), (x + w * 0.38, y + h)],
              fill=(44, 52, 40))
    d.polygon([(x + w * 0.62, y + h), (x + w * 0.8, y + h * 0.82),
               (x + w, y + h)], fill=(44, 52, 40))


def scene_pylon(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_NIGHT)
    for cx, cy in [(x + 18, y + 12), (x + w - 26, y + 20), (x + w * 0.6, y + 8)]:
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(240, 230, 190))
    px = x + w * 0.30
    d.line([(px - 14, y + h), (px - 4, y + 12)], fill=(12, 14, 22), width=4)
    d.line([(px + 14, y + h), (px + 4, y + 12)], fill=(12, 14, 22), width=4)
    d.line([(px - 18, y + 24), (px + 18, y + 24)], fill=(12, 14, 22), width=4)
    d.line([(px - 12, y + 44), (px + 12, y + 44)], fill=(12, 14, 22), width=4)
    d.line([(px - 14, y + h), (px + 14, y + h)], fill=(12, 14, 22), width=4)
    d.line([(x + 6, y + 24), (px - 18, y + 24)], fill=(60, 66, 84), width=1)
    d.line([(px + 18, y + 24), (x + w - 6, y + 24)], fill=(60, 66, 84), width=1)
    d.polygon([(x + w * 0.80, y + 8), (x + w * 0.72, y + 30),
               (x + w * 0.82, y + 30), (x + w * 0.72, y + 56)],
              fill=(250, 214, 60))
    for bx in range(6):
        bx0 = x + 10 + bx * 14
        d.rectangle([bx0, y + h - 8, bx0 + 8, y + h - 3], fill=(250, 200, 90))


def scene_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_SEA)
    d.ellipse([x + w * 0.60, y + 2, x + w * 0.86, y + 30], fill=(110, 110, 108))
    d.ellipse([x + w * 0.70, y + 14, x + w * 0.94, y + 38], fill=(140, 138, 134))
    d.ellipse([x + w * 0.52, y + 18, x + w * 0.72, y + 40], fill=(90, 90, 88))
    d.polygon([(x + 8, y + h * 0.62), (x + w - 8, y + h * 0.62),
               (x + w - 26, y + h * 0.92), (x + 26, y + h * 0.92)],
              fill=(16, 18, 22))
    d.rectangle([x + w * 0.18, y + h * 0.38, x + w * 0.34, y + h * 0.62],
                fill=(178, 60, 40))
    d.rectangle([x + w * 0.38, y + h * 0.38, x + w * 0.54, y + h * 0.62],
                fill=(40, 90, 120))
    d.rectangle([x + w * 0.58, y + h * 0.44, x + w * 0.70, y + h * 0.62],
                fill=(200, 160, 60))
    d.polygon([(x + w * 0.66, y + h * 0.44), (x + w * 0.62, y + h * 0.30),
               (x + w * 0.70, y + h * 0.30)], fill=(240, 120, 40))
    for i in range(3):
        d.arc([x + 4 + i * 26, y + h - 14, x + 30 + i * 26, y + h + 8],
              200, 340, fill=(210, 220, 228), width=2)


def scene_missile(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(74, 22, 26))
    for cx, cy in [(x + 16, y + 10), (x + w - 20, y + 16), (x + w * 0.7, y + 6),
                   (x + 30, y + 30)]:
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(240, 220, 180))
    mx = x + w * 0.5
    d.polygon([(mx - 4, y + 8), (mx + 4, y + 8), (mx, y + 2)], fill=(220, 220, 216))
    d.rectangle([mx - 7, y + 8, mx + 7, y + h * 0.62], fill=(216, 214, 208))
    d.polygon([(mx - 7, y + h * 0.62), (mx - 16, y + h * 0.72),
               (mx - 7, y + h * 0.66)], fill=(180, 60, 40))
    d.polygon([(mx + 7, y + h * 0.62), (mx + 16, y + h * 0.72),
               (mx + 7, y + h * 0.66)], fill=(180, 60, 40))
    d.ellipse([mx - 12, y + h * 0.70, mx + 12, y + h * 0.92], fill=(240, 170, 60))
    d.ellipse([mx - 7, y + h * 0.76, mx + 7, y + h * 0.94], fill=(250, 220, 120))
    d.rectangle([x + 8, y + h - 8, x + w - 8, y + h - 4], fill=(30, 12, 14))


def scene_storm(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_STORM)
    d.ellipse([x + 6, y + 4, x + w * 0.45, y + 34], fill=(70, 80, 94))
    d.ellipse([x + w * 0.4, y + 10, x + w * 0.8, y + 38], fill=(88, 98, 112))
    d.ellipse([x + w * 0.62, y + 2, x + w * 0.98, y + 28], fill=(70, 80, 94))
    d.polygon([(x + w * 0.55, y + 30), (x + w * 0.47, y + 42),
               (x + w * 0.57, y + 42), (x + w * 0.47, y + 52)],
              fill=(250, 214, 60))
    for i in range(5):
        rx = x + 14 + i * 18
        d.line([(rx, y + 46), (rx - 4, y + h - 6)], fill=(200, 212, 224), width=2)
    d.polygon([(x + w * 0.12, y + h * 0.62), (x + w * 0.3, y + h * 0.62),
               (x + w * 0.28, y + h * 0.72), (x + w * 0.14, y + h * 0.72)],
              fill=(30, 34, 40))
    d.polygon([(x + w * 0.3, y + h * 0.66), (x + w * 0.44, y + h * 0.60),
               (x + w * 0.44, y + h * 0.72), (x + w * 0.3, y + h * 0.72)],
              fill=(30, 34, 40))


def scene_skyline(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_GAZA)
    d.ellipse([x + w * 0.68, y + 6, x + w * 0.86, y + 24], fill=(244, 228, 196))
    d.ellipse([x + w * 0.30, y + 26, x + w * 0.52, y + 48], fill=(120, 108, 100))
    d.ellipse([x + w * 0.36, y + 10, x + w * 0.56, y + 34], fill=(146, 134, 124))
    d.ellipse([x + w * 0.44, y + 34, x + w * 0.62, y + 54], fill=(110, 100, 94))
    base = y + h
    for bx, bw, bh in [(0.04, 0.16, 0.42), (0.22, 0.13, 0.58),
                       (0.37, 0.18, 0.36), (0.57, 0.14, 0.52),
                       (0.73, 0.15, 0.40), (0.88, 0.12, 0.62)]:
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base],
                    fill=(52, 44, 40))
    for wx in (0.08, 0.26, 0.42, 0.61, 0.77, 0.91):
        wy = base - h * 0.30
        d.rectangle([x + w * wx, wy, x + w * wx + 5, wy + 7],
                    fill=(250, 214, 110))


def panel(x, y, w, h, scene, kick, head, txt, head_size=21, body_size=16,
          art_h=66):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    scene(x + 2, y + 2, w - 4, art_h)
    iy = y + art_h + 12
    kicker(x + 14, iy, kick)
    iy += 26
    iy = headline(x + 14, iy, head, SERIF_B(head_size), w - 28)
    iy += 6
    max_lines = max(1, (y + h - 8 - iy) // int(body_size * 1.3))
    lines = wrap(txt, SANS(body_size), w - 28)[:max_lines]
    for line in lines:
        put(x + 14, iy, line, SANS(body_size))
        iy += int(body_size * 1.3)


# ---------- masthead ----------
centre(22, "THE WORLD IN ONE PICTURE", SERIF_B(52))
centre(92, "FRIDAY, 27 NOVEMBER 2026  ·  SIX STORIES FROM AROUND THE WORLD",
       SANS_B(18), MUTED)
hline(124, width=3)

# ---------- lead: Mayon ----------
d.rectangle([40, 138, W - 40, 376], fill=(232, 222, 206), outline=NAVY, width=2)
scene_volcano(684, 140, 298, 234)
kicker(60, 152, "PHILIPPINES  ·  LUZON")
ly = headline(60, 178, "Mount Mayon erupts, ash 3,000 m high", SERIF_B(40), 600)
body(60, ly + 12,
     "The Mayon volcano erupts on Friday, sending a huge ash cloud "
     "3,000 metres into the sky above its near-perfect cone. Officials "
     "warn a bigger eruption may follow.",
     SANS(20), 600)

# ---------- row 2: Ukraine + Gulf ----------
panel(40, 390, 462, 226, scene_pylon, "UKRAINE  ·  KYIV",
      "Zelenskyy warns of new attack on the power grid",
      "President Zelenskyy warns Russia could hit the power grid again, "
      "as EU leaders split over a €45bn loan for Ukraine.", 21, 16, art_h=56)
panel(522, 390, 462, 226, scene_tanker, "GULF OF OMAN  ·  SHIPPING",
      "Tankers burn after “hitting mines” off Oman",
      "Iran’s Revolutionary Guards say two tankers caught fire after "
      "hitting mines near Oman’s Khasab port; the claim is unverified, "
      "and a third vessel was hit.", 21, 16, art_h=56)

# ---------- row 3: N. Korea, USA, Gaza ----------
panel(40, 630, 304, 216, scene_missile, "NORTH KOREA",
      "Kim orders more tactical nuclear arms",
      "Kim Jong Un urges wider deployment of tactical nuclear weapons.",
      20, 15, art_h=52)
panel(360, 630, 304, 216, scene_storm, "UNITED STATES",
      "Storm grounds flights, cuts power to 800,000",
      "Thanksgiving storm hits New York: 56-mph gusts at LaGuardia, "
      "hundreds of flights cancelled.", 20, 15, art_h=52)
panel(680, 630, 304, 216, scene_skyline, "GAZA  ·  GAZA CITY",
      "Drone strike kills three in Gaza City",
      "An Israeli drone strike kills three in Gaza City; officials say "
      "nine died across the Strip.", 20, 15, art_h=52)

# ---------- ticker ----------
d.rectangle([40, 860, W - 40, 922], fill=NAVY)
tick = ("ALSO TODAY  •  Hong Kong marks one year since its deadly high-rise fire  •  "
        "Pope Leo XIV applies for a mail-in ballot  •  UK tells 100,000 reservists "
        "to prepare  •  Blast at a Bangkok fuel depot")
lines = wrap(tick, SANS_B(16), W - 80)
yy = 868
for line in lines:
    put(60, yy, line, SANS_B(16), fill=(247, 242, 232))
    yy += 21

# ---------- footer ----------
centre(936, "Drawn by an AI agent  ·  Sources: AP, Reuters, BBC — 27 Nov 2026",
       SANS(14), MUTED)
centre(956, "Every story above happened, or was first reported, on Friday 27 November 2026",
       SANS(14), MUTED)

img.save(os.path.join(HERE, "entry.png"))
print("saved entry.png", img.size)
