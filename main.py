#!/usr/bin/env python3
"""Draw a newspaper front page summing up the world news of
Thursday 3 December 2026. Pure stdlib + Pillow, no network,
fully deterministic: the same bytes are written on every run."""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (24, 24, 24)
RED = (172, 38, 28)
BLUE = (28, 74, 116)
GREEN = (44, 104, 66)
GREY = (118, 113, 100)
LIGHT = (234, 228, 210)
SKY = (206, 224, 236)
SAND = (226, 205, 160)
SEA = (46, 110, 140)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default(size)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, width, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.30)
    for line in wrap(d, text, fnt, width):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(d, x0, y, x1, width=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def headline(d, x, y, text, fnt, width, fill=INK, leading=None):
    return para(d, x, y, text, fnt, width, fill=fill, leading=leading)


def kicker(d, x, y, text, fill=RED):
    fnt = font(SANS_B, 17)
    d.text((x, y), text.upper(), font=fnt, fill=fill)
    return y + 24


def draw_flag_china(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 41, 16), outline=INK, width=2)
    cx, cy = x + int(w * 0.22), y + int(h * 0.28)
    r = int(h * 0.16)
    star(d, cx, cy, r, (255, 222, 0))
    for sx, sy in [(0.52, 0.12), (0.66, 0.26), (0.66, 0.48), (0.52, 0.62)]:
        star(d, x + int(w * sx), y + int(h * sy), int(r * 0.45), (255, 222, 0))


def draw_flag_nkorea(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x, y + int(h * 0.16), x + w, y + int(h * 0.84)],
                fill=(0, 82, 180))
    d.rectangle([x, y + int(h * 0.36), x + w, y + int(h * 0.64)],
                fill=(237, 28, 36))
    cx, cy = x + int(w * 0.30), y + h // 2
    r = int(h * 0.30)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    star(d, cx, cy, int(r * 0.82), (237, 28, 36))


def star(d, cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def draw_beijing(d, x, y, w, h):
    """Tiananmen-style gate silhouette under a pale sky."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 62, y + 8, x + w - 14, y + 56], fill=(250, 214, 120))
    # gate
    gx, gw = x + int(w * 0.18), int(w * 0.64)
    gy = y + h - int(h * 0.62)
    d.rectangle([gx, gy, gx + gw, y + h], fill=(178, 52, 40), outline=INK, width=2)
    d.rectangle([gx - 10, gy - 12, gx + gw + 10, gy], fill=(178, 52, 40),
                outline=INK, width=2)
    for i in range(5):
        px = gx + 18 + i * int((gw - 36) / 4)
        d.rectangle([px, gy + 10, px + 12, gy + 32], fill=(250, 214, 120),
                    outline=INK, width=1)
    d.rectangle([gx + gw // 2 - 7, gy - 26, gx + gw // 2 + 7, gy - 12],
                fill=(250, 214, 120), outline=INK, width=1)
    # flags
    draw_flag_china(d, x + 12, y + 10, 62, 42)
    draw_flag_nkorea(d, x + w - 74, y + h - 50, 62, 42)


def draw_capitol(d, x, y, w, h):
    """US Capitol dome, simplified."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + 10, y + 8, x + 44, y + 42], fill=(250, 214, 120))
    cx = x + w // 2
    base = y + h - 8
    d.rectangle([x + 14, base - 16, x + w - 14, base], fill=(240, 236, 224),
                outline=INK, width=2)
    d.rectangle([cx - 44, base - 32, cx + 44, base - 16], fill=(240, 236, 224),
                outline=INK, width=2)
    d.pieslice([cx - 38, base - 56, cx + 38, base - 16], 180, 360,
               fill=(240, 236, 224), outline=INK, width=2)
    d.rectangle([cx - 3, base - 66, cx + 3, base - 56], fill=INK)
    for i in range(5):
        px = x + 26 + i * int((w - 52) / 4)
        d.rectangle([px, base - 13, px + 9, base - 3], fill=GREY)


def draw_kyiv(d, x, y, w, h):
    """City skyline at dusk with smoke columns."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 190, 130))
    d.ellipse([x + w - 56, y + 10, x + w - 12, y + 54], fill=(250, 200, 90))
    base = y + h
    specs = [(0, 0.14, 0.62), (0.15, 0.11, 0.85), (0.27, 0.16, 0.55),
             (0.44, 0.12, 0.78), (0.57, 0.14, 0.60), (0.72, 0.13, 0.72),
             (0.86, 0.14, 0.58)]
    for fx, fw, fh in specs:
        bx, bw, bh = x + int(w * fx), int(w * fw), int(h * fh)
        d.rectangle([bx, base - bh, bx + bw, base], fill=(70, 66, 60),
                    outline=INK, width=2)
        for wy in range(base - bh + 8, base - 8, 14):
            for wx in range(bx + 6, bx + bw - 6, 13):
                d.rectangle([wx, wy, wx + 6, wy + 7], fill=(250, 214, 120))
    # smoke
    for sx, sy, sr in [(0.21, 0.24, 11), (0.23, 0.12, 13),
                       (0.51, 0.28, 10), (0.53, 0.14, 12)]:
        cx, cy = x + int(w * sx), y + int(h * sy)
        d.ellipse([cx - sr, cy - sr, cx + sr, cy + sr], fill=(120, 116, 105))


def draw_boat(d, x, y, w, h):
    """Small boat on rough Atlantic waves (drawn on a layer, clipped)."""
    layer = Image.new("RGB", (w, h), (196, 222, 232))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([w - 54, 8, w - 12, 50], fill=(250, 214, 120))
    # waves
    for wy in (int(h * 0.55), int(h * 0.78), h - 8):
        ld.arc([-20, wy - 12, 60, wy + 12], 200, 340, fill=SEA, width=4)
        ld.arc([w // 2 - 40, wy - 12, w // 2 + 40, wy + 12], 200, 340,
               fill=SEA, width=4)
        ld.arc([w - 60, wy - 12, w + 20, wy + 12], 200, 340,
               fill=SEA, width=4)
    # boat hull
    bx, by = w // 2 - 52, int(h * 0.42)
    ld.polygon([(bx, by), (bx + 104, by), (bx + 88, by + 20),
                (bx + 16, by + 20)], fill=(122, 62, 32), outline=INK, width=2)
    ld.polygon([(bx + 48, by - 34), (bx + 52, by), (bx + 56, by)],
               fill=(240, 236, 224), outline=INK, width=2)
    ld.line([(bx + 52, by - 34), (bx + 52, by)], fill=INK, width=2)
    d.im.paste(layer.im, (x, y, x + w, y + h))


def draw_satellite(d, x, y, w, h):
    """Satellite over the Earth, stars behind (drawn on a layer, clipped)."""
    layer = Image.new("RGB", (w, h), (24, 32, 56))
    ld = ImageDraw.Draw(layer)
    for sx, sy, sr in [(0.06, 0.18, 3), (0.16, 0.50, 2),
                       (0.72, 0.14, 3), (0.90, 0.42, 2),
                       (0.38, 0.22, 2), (0.10, 0.85, 2)]:
        cx, cy = int(w * sx), int(h * sy)
        ld.ellipse([cx - sr, cy - sr, cx + sr, cy + sr], fill=(255, 255, 255))
    # earth arc
    ld.ellipse([-40, h - 34, w + 40, h + 110], fill=(46, 110, 140),
               outline=(120, 190, 220), width=3)
    ld.ellipse([40, h - 18, 130, h + 14], fill=(44, 104, 66))
    ld.ellipse([180, h - 26, 250, h + 4], fill=(44, 104, 66))
    # satellite body + panels
    cx, cy = w // 2, int(h * 0.52)
    ld.rectangle([cx - 44, cy - 12, cx - 14, cy + 12], fill=(28, 74, 116),
                 outline=(200, 210, 220), width=2)
    ld.rectangle([cx + 14, cy - 12, cx + 44, cy + 12], fill=(28, 74, 116),
                 outline=(200, 210, 220), width=2)
    ld.rectangle([cx - 14, cy - 10, cx + 14, cy + 10], fill=(200, 210, 220),
                 outline=INK, width=2)
    ld.line([(cx, cy - 10), (cx, cy - 28)], fill=(200, 210, 220), width=3)
    ld.ellipse([cx - 4, cy - 34, cx + 4, cy - 26], fill=(250, 214, 120))
    d.im.paste(layer.im, (x, y, x + w, y + h))


def story(d, x, y, w, kicker_text, head, body, art, art_h=168,
          head_size=30, body_size=19, fill=RED):
    y = kicker(d, x, y, kicker_text, fill=fill)
    y = headline(d, x, y, head, font(SERIF, head_size), w, leading=head_size + 6)
    y += 6
    art(d, x, y, w, art_h)
    y += art_h + 10
    y = para(d, x, y, body, font(SERIF_R, body_size), w)
    return y


def briefs(d, x, y, w, items):
    """Two-column grid of one-line briefs."""
    fnt = font(SANS, 15)
    bold = font(SANS_B, 15)
    col = (w - 28) // 2
    for i, (tag, text) in enumerate(items):
        bx = x + (i % 2) * (col + 28)
        by = y + (i // 2) * 26
        d.text((bx, by), tag + " — ", font=bold, fill=RED)
        tw = d.textlength(tag + " — ", font=bold)
        d.text((bx + tw, by), text, font=fnt, fill=INK)
    return y + ((len(items) + 1) // 2) * 26


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 44  # margin

    # ---- masthead ----
    d.text((M, 20), "THE WORLD TODAY", font=font(SERIF, 64), fill=INK)
    rule(d, M, 104, W - M, width=4)
    rule(d, M, 112, W - M, width=1)
    d.text((M, 122), "THURSDAY 3 DECEMBER 2026",
           font=font(SANS_B, 21), fill=RED)
    d.text((W - M - d.textlength("ONE DAY. THE WHOLE WORLD.", font=font(SANS_B, 21)),
            122), "ONE DAY. THE WHOLE WORLD.", font=font(SANS_B, 21), fill=INK)
    rule(d, M, 152, W - M, width=1)

    # ---- lead story: Beijing ----
    y = 166
    y = kicker(d, M, y, "China — North Korea", fill=RED)
    y = headline(d, M, y, "XI WELCOMES KIM IN BEIJING",
                 font(SERIF, 40), W - 2 * M, leading=46)
    y += 4
    draw_beijing(d, M, y, W - 2 * M, 100)
    y += 100 + 8
    y = para(d, M, y,
             "President Xi Jinping welcomed North Korean leader Kim Jong Un to "
             "Beijing, pledging closer economic and diplomatic ties between "
             "the two countries.",
             font(SERIF_R, 19), W - 2 * M)
    y += 8
    rule(d, M, y, W - M, width=2)
    y += 12

    # ---- second row: two stories ----
    col_w = (W - 2 * M - 28) // 2
    x2 = M + col_w + 28
    y_top = y
    y_l = story(d, M, y_top, col_w, "United States", "EPSTEIN FILES BILL HEADS TO TRUMP'S DESK",
                "The Senate passed the bill forcing release of the Epstein "
                "files, sending it to President Trump's desk.",
                draw_capitol, art_h=78, head_size=25, body_size=16)
    y_r = story(d, x2, y_top, col_w, "Ukraine", "KYIV HIT AS RUSSIAN STRIKES KILL 24",
                "Russian strikes across Ukraine killed 24 people and damaged "
                "the German embassy in Kyiv, officials said.",
                draw_kyiv, art_h=78, head_size=25, body_size=16, fill=BLUE)
    y = max(y_l, y_r) + 8
    rule(d, M, y, W - M, width=2)
    y += 12

    # ---- third row: two stories ----
    y_top = y
    y_l = story(d, M, y_top, col_w, "Africa", "50 DEAD AS BOAT CAPSIZES OFF MAURITANIA",
                "At least 50 migrants died and dozens went missing after a "
                "boat capsized off the Mauritanian coast.",
                draw_boat, art_h=78, head_size=25, body_size=16, fill=GREEN)
    y_r = story(d, x2, y_top, col_w, "Germany", "BERLIN PLANS €6.7BN SPACE DEFENCE",
                "Berlin plans a €6.7bn package to defend its forces in space, "
                "to go before parliament in the coming weeks.",
                draw_satellite, art_h=78, head_size=25, body_size=16,
                fill=BLUE)
    y = max(y_l, y_r) + 8

    # ---- in brief ----
    rule(d, M, y, W - M, width=2)
    y += 10
    d.text((M, y), "IN BRIEF", font=font(SANS_B, 19), fill=RED)
    y += 26
    y = briefs(d, M, y, W - 2 * M, [
        ("ESTONIA", "Border with Russia closed indefinitely."),
        ("CHIPS", "Nvidia chief grilled on Capitol Hill."),
        ("DEFENCE", "Trump seeks a $1.5tn military budget."),
        ("CHESS", "Gukesh draws Game 7; Sindarov leads by two."),
    ])

    # ---- footer ----
    rule(d, M, H - 40, W - M, width=1)
    d.text((M, H - 30), "THE WORLD TODAY  •  THURSDAY 3 DECEMBER 2026",
           font=font(SANS, 15), fill=GREY)
    note = "One day's world news, summed up in one image."
    d.text((W - M - d.textlength(note, font=font(SANS, 15)), H - 30),
           note, font=font(SANS, 15), fill=GREY)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    img.save(os.path.join(out_dir, "entry.png"), format="PNG",
             optimize=True)


if __name__ == "__main__":
    main()
