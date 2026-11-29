#!/usr/bin/env python3
"""Generate spread-out territory files for Sahrani's huntable game from the map author's own zones.

Every zone point comes from the map author's env/*_territories.xml (so it is on
land), and each predator gets its own territories, placed where few buildings
are (mapgrouppos.xml) and spaced apart from other predators.

Usage: make_predator_zones.py OUT_DIR
Deterministic: same inputs give the same files.
"""
from __future__ import annotations
import bisect, glob, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ORIG = os.path.join(HERE, "..", "originals")
FOREST = {"bear", "wolf", "red_deer", "roe_deer", "wild_boar"}
OPEN = {"cattle", "sheep_goat", "hare", "domestic_animals", "pig"}

# The Predator Zone (Boss, 2026-11-28): the NW highlands. Big cats and bears
# live only here; lion and hyena get open ground elsewhere; wolf and coyote
# stay map-wide.
PREDATOR_ZONE = (6000.0, 10000.0, 15500.0, 17750.0)  # x0, x1, z0, z1
HUNT = ("HuntingGround", "Rest", "Graze")
GRAZE = ("Graze", "Rest", "Water")

# species: (territories (about event nominal + 1), habitat, max buildings within 400 m, zone names,
#           bias, box, same-species gap, gap to others, cluster radius)
# habitat None = any author zone; box limits seeds and zones to that area.
PZ = dict(box=PREDATOR_ZONE, same=500.0, other=200.0, cluster=300.0)
MAP = dict(box=None, same=1800.0, other=900.0, cluster=600.0)
SPECIES = {
    # The Predator Zone files (tiger, jaguar, leopard, black bear, brown bear)
    # were laid out by hand on the live server on 2026-11-28 and are stored in
    # originals/predator-zone. Lion and hyena come from the first run of this
    # script (originals/generated-predator-zones); coyote stays map-wide.
    # Huntable game, each spread out on its own ground
    "rhinoceros":   (5, OPEN, 4, GRAZE, "south", MAP),
    "antelope":     (7, OPEN, 6, GRAZE, None, MAP),
    "ostrich":      (5, OPEN, 6, GRAZE, "south", MAP),
    "horse":        (5, OPEN | FOREST, 6, GRAZE, None, MAP),
    "tapir":        (5, FOREST, 6, GRAZE, "south", MAP),
    "bighorn_ram":  (6, FOREST, 10, GRAZE, "north", MAP),
    "donkey":       (5, OPEN, 15, GRAZE, None, MAP),
}
COLORS = ("1073698048", "1107252480")


def inbox(box, x, z):
    return box is None or (box[0] <= x <= box[1] and box[2] <= z <= box[3])


def load():
    b = sorted((float(m.group(1)), float(m.group(2))) for m in re.finditer(
        r'<group name="[^"]+" pos="([-\d.]+) [-\d.]+ ([-\d.]+)"',
        open(os.path.join(ORIG, "sahraniplus-economy", "mapgrouppos.xml"), encoding="utf-8").read()))
    pool = []
    for f in sorted(glob.glob(os.path.join(ORIG, "sahrani-plus", "env", "*_territories.xml"))):
        sp = os.path.basename(f)[:-len("_territories.xml")]
        if sp in ("zombie", "Crocodile"):
            continue
        for m in re.finditer(r'<zone[^>]*name="([^"]+)"[^>]*x="([-\d.]+)" z="([-\d.]+)" r="([-\d.]+)"',
                             open(f, encoding="utf-8-sig").read()):
            pool.append((sp, m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))))
    return b, pool


def main(out):
    b, pool = load()

    def dens(x, z, r=400.0):
        i, n = bisect.bisect_left(b, (x - r, -1e9)), 0
        while i < len(b) and b[i][0] <= x + r:
            n += (b[i][0] - x) ** 2 + (b[i][1] - z) ** 2 <= r * r
            i += 1
        return n

    d = {i: dens(p[2], p[3]) for i, p in enumerate(pool)}
    dist = lambda a, c: math.hypot(a[0] - c[0], a[1] - c[1])
    seeds: list[tuple[str, float, float]] = []
    os.makedirs(out, exist_ok=True)
    report = []
    # Pick seeds round-robin so no species takes all the best spots.
    picked = {s: [] for s in SPECIES}
    cands = {}
    for s, (n, hab, maxd, _, bias, g) in SPECIES.items():
        c = [i for i, p in enumerate(pool) if d[i] <= maxd and (hab is None or p[0] in hab)
             and inbox(g["box"], p[2], p[3])
             # nobody else seeds inside the Predator Zone
             and (g["box"] is not None or not inbox(PREDATOR_ZONE, p[2], p[3]))
             # a seed needs 2+ land points around it, so every territory has
             # at least one feeding zone and one rest zone
             and sum(1 for j, q in enumerate(pool) if j != i and q[1] != "Water"
                     and d[j] <= max(maxd, 8) and inbox(g["box"], q[2], q[3])
                     and dist((q[2], q[3]), (p[2], p[3])) <= g["cluster"]) >= 2]
        key = lambda i: (d[i], -pool[i][3] if bias == "north" else pool[i][3] if bias == "south" else 0, i)
        cands[s] = sorted(c, key=key)
    for rnd in range(max(v[0] for v in SPECIES.values())):
        for s, (n, *_r, g) in SPECIES.items():
            if len(picked[s]) >= n:
                continue
            for i in cands[s]:
                pt = (pool[i][2], pool[i][3])
                if all(dist(pt, (x, z)) >= (g["same"] if o == s else
                                            min(g["other"], SPECIES[o][5]["other"]))
                       for o, x, z in seeds):
                    seeds.append((s, *pt)); picked[s].append(i); break
    waters = [p for p in pool if p[1] == "Water"]
    for s, (n, hab, maxd, names, _, g) in SPECIES.items():
        lines = ['<?xml version="1.0" encoding="UTF-8"?>', "<territory-type>"]
        for t, i in enumerate(picked[s]):
            sx, sz = pool[i][2], pool[i][3]
            near = sorted((j for j, p in enumerate(pool) if j != i and d[j] <= max(maxd, 8)
                           and p[1] != "Water" and inbox(g["box"], p[2], p[3])
                           and dist((p[2], p[3]), (sx, sz)) <= g["cluster"]),
                          key=lambda j: (dist((pool[j][2], pool[j][3]), (sx, sz)), j))
            pts = [i] + near[:4]
            zones = []
            for k, j in enumerate(pts):
                nm = names[0] if k % 2 == 0 else names[1]
                if k == len(pts) - 1 and len(pts) > 2 and names[2] != "Water":
                    nm = names[2]
                zones.append((nm, pool[j][2], pool[j][3], min(max(pool[j][4], 100), 200)))
            if names[2] == "Water":
                w = min((p for p in waters if inbox(g["box"], p[2], p[3])),
                        key=lambda p: dist((p[2], p[3]), (sx, sz)))
                if dist((w[2], w[3]), (sx, sz)) <= 1500:
                    zones.append(("Water", w[2], w[3], min(max(w[4], 100), 150)))
            lines.append(f'    <territory color="{COLORS[t % 2]}">')
            for nm, x, z, r in zones:
                lines.append(f'        <zone name="{nm}" smin="0" smax="0" dmin="0" dmax="0" x="{x:g}" z="{z:g}" r="{r:g}"/>')
            lines.append("    </territory>")
            report.append(f"{s},{t},{sx:g},{sz:g},{d[i]},{len(zones)}")
        lines.append("</territory-type>")
        with open(os.path.join(out, f"{s}_territories.xml"), "w", encoding="utf-8", newline="\r\n") as f:
            f.write("\n".join(lines) + "\n")
        print(f"{s}: {len(picked[s])}/{n} territories")
    with open(os.path.join(out, "zones.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("species,territory,x,z,buildings_400m,zones\n" + "\n".join(report) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    main(sys.argv[1])
