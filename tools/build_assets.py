#!/usr/bin/env python3
"""
Convert staged PNG frame sets into Crystal .Lib libraries at the exact paths
the client expects. Calls WilBuilder.exe (the C# converter) once per library.

Usage:
  build_assets.py <wilbuilder_dll> <staging_dir> <client_data_dir>

Layout produced under <client_data_dir>:
  Data/<Name>.Lib               (root UI/static libs)
  Data/<Dir>/<NN>.Lib           (character equipment, gates, NPCs, etc.)
  Data/Monster/<NNN>.Lib        (monsters)
  Data/Map/<Set>/<Name>.Lib     (map tiles/objects)
"""

import os
import subprocess
import sys

WILBUILDER_DLL = sys.argv[1] if len(sys.argv) > 1 else "tools/WilBuilder/bin/Release/net8.0-windows7.0/WilBuilder.dll"
STAGING = sys.argv[2] if len(sys.argv) > 2 else "tools/_frames"
DATA = sys.argv[3] if len(sys.argv) > 3 else "game/Client/Data"
DOTNET = r"C:\Program Files\dotnet\dotnet.exe"


def convert_all(stage_dir, out_dir, label):
    """Each immediate subdirectory of stage_dir is one library's PNG frames."""
    if not os.path.isdir(stage_dir):
        print(f"[skip] {label}: no staging dir {stage_dir}")
        return 0
    names = sorted(n for n in os.listdir(stage_dir)
                   if os.path.isdir(os.path.join(stage_dir, n)))
    os.makedirs(out_dir, exist_ok=True)
    ok = 0
    for name in names:
        frames = os.path.join(stage_dir, name)
        pngs = [f for f in os.listdir(frames) if f.lower().endswith(".png")]
        if not pngs:
            continue
        out = os.path.join(out_dir, name + ".Lib")
        r = subprocess.run([DOTNET, WILBUILDER_DLL, frames, out],
                           capture_output=True, text=True)
        if r.returncode == 0:
            ok += 1
        else:
            print(f"[FAIL] {label}/{name}: {r.stdout.strip()} {r.stderr.strip()}")
    print(f"[ok] {label}: {ok}/{len(names)} libraries => {out_dir}")
    return ok


def main():
    total = 0
    # root libs
    total += convert_all(os.path.join(STAGING, "root"), DATA, "root")
    # character equipment dirs
    char_stage = os.path.join(STAGING, "char")
    if os.path.isdir(char_stage):
        for d in sorted(os.listdir(char_stage)):
            if os.path.isdir(os.path.join(char_stage, d)):
                total += convert_all(os.path.join(char_stage, d),
                                     os.path.join(DATA, d), f"char/{d}")
    # monsters
    total += convert_all(os.path.join(STAGING, "monster"),
                         os.path.join(DATA, "Monster"), "Monster")
    # map tiles
    map_stage = os.path.join(STAGING, "map")
    if os.path.isdir(map_stage):
        for d in sorted(os.listdir(map_stage)):
            if os.path.isdir(os.path.join(map_stage, d)):
                total += convert_all(os.path.join(map_stage, d),
                                     os.path.join(DATA, "Map", d), f"map/{d}")

    print(f"[DONE] {total} .Lib libraries generated under {DATA}")


if __name__ == "__main__":
    main()
