#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Legend of Mir Local - Static Readiness Verification

Verifies that the Crystal engine + Jev database provide all systems required
for the single-player game, and that the runtime is correctly deployed.
This is a static check: it does NOT launch the GUI or require interaction.
GUI-visible behaviours (login, movement, combat, loot) must be confirmed
visually by the user.

Usage:  python tools/verify_game.py
"""
import os
import sys
import struct

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CRYSTAL = os.path.join(ROOT, "vendor", "Crystal")
DB = os.path.join(ROOT, "vendor", "Crystal.Database", "Jev")
GAME = os.path.join(ROOT, "game")
SERVER = os.path.join(GAME, "Server")
CLIENT = os.path.join(GAME, "Client")

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def exists(path):
    return os.path.exists(path)


def count_files(dirpath, suffix=None):
    n = 0
    if not os.path.isdir(dirpath):
        return 0
    for _, _, files in os.walk(dirpath):
        for f in files:
            if suffix is None or f.lower().endswith(suffix.lower()):
                n += 1
    return n


def glob_count(dirpath, pattern):
    import glob
    return len(glob.glob(os.path.join(dirpath, pattern), recursive=True))


print("=" * 62)
print("  Legend of Mir Local - Static Readiness Verification")
print("=" * 62)
print()

# --- 1. Runtime deployment ---
print("[1/5] Runtime deployment")
check("dotnet SDK installed", exists(r"C:\Program Files\dotnet\dotnet.exe"),
      r"C:\Program Files\dotnet\dotnet.exe")
check("Server.dll deployed", exists(os.path.join(SERVER, "Server.dll")))
check("Client.dll deployed", exists(os.path.join(CLIENT, "Client.dll")))
check("Server.MirDB deployed", exists(os.path.join(SERVER, "Server.MirDB")))
check("Configs deployed", count_files(os.path.join(SERVER, "Configs")) >= 20,
      "%d files" % count_files(os.path.join(SERVER, "Configs")))
check("Maps deployed", glob_count(os.path.join(SERVER, "Maps"), "*.map") > 0,
      "%d maps" % glob_count(os.path.join(SERVER, "Maps"), "*.map"))
libs = count_files(os.path.join(CLIENT, "Data"), ".Lib")
check("Client asset libraries deployed", libs >= 50, "%d .Lib" % libs)

# --- 2. Engine source systems ---
print("[2/5] Engine source systems")
src_checks = {
    "Character creation": [
        os.path.join(CRYSTAL, "Server", "MirDatabase", "AccountInfo.cs"),
        os.path.join(CRYSTAL, "Server", "MirDatabase", "CharacterInfo.cs"),
    ],
    "Combat / monster": [
        os.path.join(CRYSTAL, "Server", "MirObjects", "MonsterObject.cs"),
        os.path.join(CRYSTAL, "Server", "MirEnvir", "Envir.cs"),
    ],
    "Inventory / equipment": [
        os.path.join(CRYSTAL, "Server", "MirObjects", "ItemObject.cs"),
        os.path.join(CRYSTAL, "Server", "MirObjects", "HumanObject.cs"),
    ],
    "Magic / skills": [
        os.path.join(CRYSTAL, "Server", "MirDatabase", "MagicInfo.cs"),
    ],
    "Quest system": [
        os.path.join(CRYSTAL, "Server", "MirDatabase", "QuestInfo.cs"),
        os.path.join(CRYSTAL, "Server", "MirDatabase", "QuestProgressInfo.cs"),
    ],
    "NPC scripts": [
        os.path.join(CRYSTAL, "Server", "MirObjects", "NPC", "NPCScript.cs"),
    ],
    "Refine / upgrade": [
        os.path.join(CRYSTAL, "Server", "MirObjects", "PlayerObject.cs"),
    ],
}
for label, paths in src_checks.items():
    check("source: " + label, all(exists(p) for p in paths))

# --- 3. Database content scale ---
print("[3/5] Database content scale")
maps = count_files(os.path.join(DB, "Maps"), ".map")
quests = count_files(os.path.join(DB, "Envir", "Quests"), ".txt")
npcs = count_files(os.path.join(DB, "Envir", "NPCs"), ".txt")
drops = count_files(os.path.join(DB, "Envir", "Drops"), ".txt")
goods = count_files(os.path.join(DB, "Envir", "Goods"), ".msd")
recipes = count_files(os.path.join(DB, "Envir", "Recipe"), ".txt")
check("maps >= 2", maps >= 2, "%d" % maps)
check("quests >= 15", quests >= 15, "%d" % quests)
check("NPC scripts present", npcs > 0, "%d" % npcs)
check("drop configs present", drops > 0, "%d" % drops)
check("item configs >= 50", goods >= 50, "%d" % goods)
check("recipes present", recipes > 0, "%d" % recipes)

# --- 4. Three classes + config-driven ---
print("[4/5] Class configs & data-driven settings")
for cls in ("Warrior", "Wizard", "Taoist"):
    check("class config: " + cls,
          exists(os.path.join(SERVER, "Configs", "BaseStats%s.ini" % cls)))
setup = os.path.join(SERVER, "Configs", "Setup.ini")
if exists(setup):
    txt = open(setup, "r", encoding="utf-8", errors="ignore").read()
    check("local server IP 127.0.0.1", "IPAddress=127.0.0.1" in txt)
    check("port 7000", "Port=7000" in txt)
    check("new accounts allowed", "AllowNewAccount=True" in txt)
else:
    check("Setup.ini", False)
for ini in ("ExpList.ini", "RefineSystem.ini", "WorldMap.ini"):
    check("config: " + ini, exists(os.path.join(SERVER, "Configs", ini)))

# --- 5. Asset library format validity ---
print("[5/5] Asset library format spot-check")
import random
lib_files = []
for root, _, files in os.walk(os.path.join(CLIENT, "Data")):
    for f in files:
        if f.lower().endswith(".lib"):
            lib_files.append(os.path.join(root, f))
random.seed(42)
sample = random.sample(lib_files, min(8, len(lib_files)))
valid = 0
for p in sample:
    try:
        d = open(p, "rb").read()
        ver, cnt, _ = struct.unpack_from("<iii", d, 0)
        off = struct.unpack_from("<i", d, 12)[0]
        w, h = struct.unpack_from("<hh", d, off)
        if ver >= 2 and cnt >= 1 and w > 0 and h > 0:
            valid += 1
    except Exception:
        pass
check("sampled .Lib files valid", valid == len(sample),
      "%d/%d" % (valid, len(sample)))

# --- Report ---
print()
print("=" * 62)
passed = sum(1 for _, ok, _ in results if ok)
total = len(results)
for name, ok, detail in results:
    mark = "PASS" if ok else "FAIL"
    print("  [%s] %s%s" % (mark, name, ("  (" + detail + ")") if detail else ""))
print("=" * 62)
print("  RESULT: %d/%d checks passed" % (passed, total))
print("  NOTE: GUI-visible behaviour requires visual confirmation by user.")
print("=" * 62)

sys.exit(0 if passed == total else 1)
