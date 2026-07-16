"""
Pixel-art black cat sprite generator.
Draws every frame in code (no external image files needed) so the whole
pet is a single portable folder.
"""

from PIL import Image, ImageDraw

BLACK = (35, 33, 38, 255)
BLACK_SHINE = (55, 52, 58, 255)   # subtle highlight, not a tabby patch
DARK = (15, 14, 16, 255)
EYE = (255, 255, 255, 255)         # white cat eyes
PINK = (232, 150, 160, 255)
WHITE = (255, 255, 255, 255)

W, H = 32, 28


def _base(pose, direction, frame):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    bob = 0
    leg_shift = 0
    stretch = 0
    if pose == "walk":
        bob = 1 if frame % 2 == 0 else 0
        leg_shift = 2 if frame % 2 == 0 else -2
    if pose == "pounce":
        bob = -2
    if pose == "stretch":
        stretch = 5
        bob = 2

    body_y = 14 + bob

    if direction == "right":
        tail_pts = [(4, body_y + 4), (1, body_y - 2), (2, body_y - 8)]
    else:
        tail_pts = [(W - 4, body_y + 4), (W - 1, body_y - 2), (W - 2, body_y - 8)]
    if pose == "sleep":
        tail_pts = [(p[0], body_y + 6) for p in tail_pts]
    d.line(tail_pts, fill=BLACK, width=3)

    d.ellipse([10 - leg_shift, body_y + 8, 14 - leg_shift, body_y + 12], fill=BLACK)
    d.ellipse([18 + leg_shift, body_y + 8, 22 + leg_shift, body_y + 12], fill=BLACK)

    if pose == "stretch":
        d.ellipse([8 - stretch, body_y, 24 + stretch, body_y + 10], fill=BLACK)
    else:
        d.ellipse([8, body_y - 4, 24, body_y + 10], fill=BLACK)

    d.ellipse([9 - leg_shift, body_y + 8, 13 - leg_shift, body_y + 12], fill=BLACK)
    d.ellipse([19 + leg_shift, body_y + 8, 23 + leg_shift, body_y + 12], fill=BLACK)

    head_cx = 22 if direction == "right" else 10
    if pose == "stretch":
        head_cx = 26 if direction == "right" else 6
    head_y = body_y - 10
    if pose == "sleep":
        head_y += 4
    if pose == "stretch":
        head_y += 6
    d.ellipse([head_cx - 8, head_y, head_cx + 8, head_y + 14], fill=BLACK)

    ear_lift = -3 if pose == "alert" else 0
    if pose == "play":
        ear_lift = -2 if frame % 2 == 0 else 1
    d.polygon([(head_cx - 7, head_y + 2), (head_cx - 9, head_y - 6 + ear_lift), (head_cx - 2, head_y - 1)], fill=BLACK)
    d.polygon([(head_cx - 6, head_y + 1), (head_cx - 7, head_y - 3 + ear_lift), (head_cx - 3, head_y)], fill=DARK)
    d.polygon([(head_cx + 7, head_y + 2), (head_cx + 9, head_y - 6 + ear_lift), (head_cx + 2, head_y - 1)], fill=BLACK)
    d.polygon([(head_cx + 6, head_y + 1), (head_cx + 7, head_y - 3 + ear_lift), (head_cx + 3, head_y)], fill=DARK)

    shine_x = head_cx - 6 if direction == "right" else head_cx + 6
    d.ellipse([shine_x - 2, head_y + 2, shine_x + 2, head_y + 6], fill=BLACK_SHINE)

    ex1, ex2 = head_cx - 4, head_cx + 4
    if pose == "sleep":
        d.line([(ex1 - 2, head_y + 7), (ex1 + 2, head_y + 7)], fill=DARK, width=1)
        d.line([(ex2 - 2, head_y + 7), (ex2 + 2, head_y + 7)], fill=DARK, width=1)
    elif pose in ("alert", "pounce", "play"):
        d.ellipse([ex1 - 3, head_y + 4, ex1 + 3, head_y + 10], fill=EYE)
        d.ellipse([ex2 - 3, head_y + 4, ex2 + 3, head_y + 10], fill=EYE)
        d.ellipse([ex1 - 1, head_y + 6, ex1 + 1, head_y + 9], fill=DARK)
        d.ellipse([ex2 - 1, head_y + 6, ex2 + 1, head_y + 9], fill=DARK)
    else:
        d.ellipse([ex1 - 2, head_y + 5, ex1 + 2, head_y + 9], fill=EYE)
        d.ellipse([ex2 - 2, head_y + 5, ex2 + 2, head_y + 9], fill=EYE)
        d.ellipse([ex1 - 1, head_y + 6, ex1, head_y + 8], fill=DARK)
        d.ellipse([ex2 - 1, head_y + 6, ex2, head_y + 8], fill=DARK)

    d.polygon([(head_cx - 1, head_y + 10), (head_cx + 1, head_y + 10), (head_cx, head_y + 11)], fill=PINK)

    if pose == "pounce":
        px = head_cx + (6 if direction == "right" else -6)
        d.ellipse([px - 2, body_y + 4, px + 2, body_y + 8], fill=BLACK)

    if pose == "play":
        paw_x = head_cx + (9 if direction == "right" else -9)
        paw_y = head_y + 4 if frame % 2 == 0 else head_y - 2
        d.ellipse([paw_x - 2, paw_y, paw_x + 2, paw_y + 4], fill=BLACK)

    return img


def _add_outline(img, color=(240, 240, 235, 255), size=1):
    """Pastes a colored silhouette behind the cat, offset in a ring around
    it, so a black cat doesn't vanish against dark desktop backgrounds."""
    alpha = img.split()[3]
    outline = Image.new("RGBA", img.size, (0, 0, 0, 0))
    for dx in range(-size, size + 1):
        for dy in range(-size, size + 1):
            if dx == 0 and dy == 0:
                continue
            shifted_alpha = Image.new("L", img.size, 0)
            shifted_alpha.paste(alpha, (dx, dy))
            layer = Image.new("RGBA", img.size, color)
            outline = Image.composite(layer, outline, shifted_alpha)
    outline.paste(img, (0, 0), img)
    return outline


def make_frame(pose="idle", direction="right", frame=0, scale=3):
    img = _add_outline(_base(pose, direction, frame))
    return img.resize((W * scale, H * scale), Image.NEAREST)


POSES = {
    "idle": [("idle", 0)],
    "walk": [("walk", 0), ("walk", 1)],
    "sleep": [("sleep", 0)],
    "alert": [("alert", 0)],
    "pounce": [("pounce", 0)],
    "play": [("play", 0), ("play", 1)],
    "stretch": [("stretch", 0)],
}


def build_frame_cache(scale=3):
    """Returns dict[(pose, direction)] -> list[PIL.Image] ready for ImageTk."""
    cache = {}
    for pose, variants in POSES.items():
        for direction in ("left", "right"):
            cache[(pose, direction)] = [
                make_frame(p, direction, f, scale) for p, f in variants
            ]
    return cache
