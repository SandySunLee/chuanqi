#!/usr/bin/env python3
"""
Generate placeholder pixel-art PNG frames for the Crystal single-player game.

Outputs PNG frame sets into a staging directory (_frames/), organized so that
each subdirectory maps to exactly one Crystal .Lib library. build_assets.py then
converts each staging set into the .Lib file at the path the client expects.

All art is generated procedurally (no copyrighted sources, zero AI credits).
These are functional placeholders: correct frame sizes/counts and complete
library coverage so the client renders without missing-library crashes.
Replace individual libraries with AI-refined art later as desired.
"""

import os
import random
import sys
from PIL import Image, ImageDraw

random.seed(20261205)

# Usage: gen_placeholder_assets.py <staging_dir>
STAGING = sys.argv[1] if len(sys.argv) > 1 else "tools/_frames"

SKIN = (222, 184, 135, 255)
CLOTH = [(70, 105, 180, 255), (150, 60, 60, 255), (60, 140, 90, 255)]
MONSTER_COLORS = [
    (120, 160, 80, 255), (180, 100, 60, 255), (90, 90, 150, 255),
    (160, 140, 60, 255), (110, 80, 130, 255), (70, 150, 150, 255),
    (190, 90, 110, 255), (100, 120, 70, 255), (140, 110, 160, 255),
    (200, 170, 90, 255),
]
ITEM_COLORS = [
    (200, 60, 60, 255), (80, 140, 200, 255), (220, 190, 70, 255),
    (120, 200, 120, 255), (180, 120, 200, 255), (150, 150, 150, 255),
]
TILE_COLORS = [(60, 90, 60, 255), (70, 100, 70, 255), (90, 85, 70, 255), (55, 75, 95, 255)]


def new_img(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def emit(stage_rel, name, w, h, n, draw_fn):
    """stage_rel: relative dir under STAGING; name: .Lib basename; frames -> PNGs."""
    d = os.path.join(STAGING, stage_rel, name)
    os.makedirs(d, exist_ok=True)
    for i in range(n):
        img = new_img(w, h)
        draw_fn(ImageDraw.Draw(img), w, h, i)
        img.save(os.path.join(d, f"{i:04d}.png"))


def draw_humanoid(color, weapon):
    def f(d, w, h, i):
        cx = w // 2
        bob = (i % 4) - 1
        d.ellipse([cx - 12, 8 + bob, cx + 12, 36 + bob], fill=SKIN)
        d.rectangle([cx - 18, 36 + bob, cx + 18, 72 + bob], fill=color)
        d.rectangle([cx - 12, 72 + bob, cx - 4, h - 4], fill=(50, 50, 70, 255))
        d.rectangle([cx + 4, 72 + bob, cx + 12, h - 4], fill=(50, 50, 70, 255))
        if weapon:
            d.line([cx + 18, 40 + bob, cx + 34, 16 + bob], fill=(210, 210, 220, 255), width=4)
    return f


def draw_monster(color):
    def f(d, w, h, i):
        cx = w // 2
        s = (i % 3) * 2
        d.ellipse([cx - 26 - s, 20, cx + 26 + s, 76], fill=color)
        d.ellipse([cx - 16, 8, cx - 4, 24], fill=(255, 240, 120, 255))
        d.ellipse([cx + 4, 8, cx + 16, 24], fill=(255, 240, 120, 255))
        d.rectangle([cx - 30, 76, cx - 10, h - 4], fill=color)
        d.rectangle([cx + 10, 76, cx + 30, h - 4], fill=color)
    return f


def draw_item(color):
    def f(d, w, h, i):
        c = ITEM_COLORS[i % len(ITEM_COLORS)]
        d.rectangle([6, 8, w - 6, h - 6], fill=c)
        d.rectangle([8, 10, 12, h - 10], fill=(255, 255, 255, 90))
    return f


def draw_icon(color):
    def f(d, w, h, i):
        d.rounded_rectangle([4, 4, w - 4, h - 4], radius=5, fill=color)
        d.line([8, 8, w - 8, h - 8], fill=(255, 255, 255, 130), width=2)
    return f


def draw_tile(color):
    def f(d, w, h, i):
        d.rectangle([0, 0, w, h], fill=color)
        d.line([0, h // 2, w, h // 2], fill=(255, 255, 255, 30), width=1)
    return f


def draw_object(color):
    def f(d, w, h, i):
        d.rectangle([8, 16, w - 8, h - 4], fill=color)
        d.polygon([(4, 20), (w // 2, 4), (w - 4, 20)], fill=color)
    return f


def main():
    print(f"[gen] staging root: {STAGING}")

    # Root-level UI/static libs -> Data/<Name>.Lib
    ui_libs = {
        "ChrSel": (64, 64, 12), "Prguse": (32, 32, 64), "Prguse2": (32, 32, 64),
        "Prguse3": (32, 32, 32), "UI_32bit": (32, 32, 128), "BuffIcon": (32, 32, 48),
        "Help": (32, 32, 16), "MMap": (32, 32, 32), "MapLinkIcon": (24, 24, 24),
        "Title": (64, 32, 16), "MagIcon": (32, 32, 48), "MagIcon2": (32, 32, 48),
        "StateItem": (32, 32, 24), "DNItems": (32, 32, 64),
        "Items_Tooltip_32bit": (32, 32, 32), "Background": (64, 64, 8),
        "Deco": (32, 32, 16), "Weather": (32, 32, 16), "Dragon": (96, 96, 16),
        "Items": (32, 32, 64), "GuildSkill": (32, 32, 32),
    }
    for name, (w, h, n) in ui_libs.items():
        c = ITEM_COLORS[sum(ord(ch) for ch in name) % len(ITEM_COLORS)]
        emit("root", name, w, h, n, draw_item(color=c) if name == "Items" else draw_icon(c))

    for name, n in [("Magic", 48), ("Magic2", 48), ("Magic3", 48), ("MagicC", 32), ("Effect", 64)]:
        emit("root", name, 48, 48, n, draw_icon((100, 80, 180, 200)))

    # Character equipment dirs -> Data/<Dir>/<NN>.Lib
    char_dirs = {
        "CArmour": 8, "CWeapon": 8, "CWeaponEffect": 4, "CHair": 6, "CHumEffect": 4,
        "AArmour": 6, "AHair": 5, "AWeapon": 8, "AHumEffect": 4,
        "ARArmour": 6, "ARHair": 5, "ARWeapon": 8, "ARHumEffect": 4,
        "Gate": 4, "Flag": 4, "Siege": 8, "NPC": 8, "Mount": 6,
        "Fishing": 4, "Pet": 6, "Transform": 6, "TransformRide2": 6,
        "TransformEffect": 4, "TransformWeaponEffect": 4, "Cursors": 4,
    }
    for dname, n in char_dirs.items():
        c = CLOTH[sum(ord(ch) for ch in dname) % len(CLOTH)]
        for i in range(n):
            emit(os.path.join("char", dname), f"{i:02d}", 96, 96, 12,
                 draw_humanoid(c, weapon="Weapon" in dname))

    # Monsters -> Data/Monster/<NNN>.Lib
    for mi in range(30):
        c = MONSTER_COLORS[mi % len(MONSTER_COLORS)]
        emit(os.path.join("monster"), f"{mi:03d}", 96, 96, 40, draw_monster(c))

    # Map tiles -> Data/Map/<Set>/<Name>.Lib (plus numbered Objects/Tiles)
    for mset in ["WemadeMir2", "ShandaMir2"]:
        for lname in ["Tiles", "Smtiles" if mset == "WemadeMir2" else "SmTiles", "Objects"]:
            c = TILE_COLORS[sum(ord(ch) for ch in lname) % len(TILE_COLORS)]
            emit(os.path.join("map", mset), lname, 48, 32, 16,
                 draw_tile(c) if "ile" in lname else draw_object(c))
        # numbered objects
        for i in range(2, 10):
            emit(os.path.join("map", mset), f"Objects{i}", 48, 32, 12, draw_object(TILE_COLORS[i % len(TILE_COLORS)]))

    print("[gen] DONE. Run build_assets.py to convert staging PNGs into .Lib libraries.")


if __name__ == "__main__":
    main()
