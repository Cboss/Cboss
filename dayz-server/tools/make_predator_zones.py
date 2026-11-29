#!/usr/bin/env python3
"""Generate predator territory files for Sahrani from the map author's own zones.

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

# species: (territories, habitat, max buildings within 400 m, zone names, north bias)
SPECIES = {
    "bengal_tiger": (7, FOREST, 4, ("HuntingGround", "Rest", "Graze"), None),
    "jaguar":       (6, FOREST, 4, ("HuntingGround", "Rest", "Graze"), "south"),
    "leopard":      (8, FOREST, 4, ("HuntingGround", "Rest", "Graze"), None),
    "black_bear":   (8, FOREST, 4, ("HuntingGround", "Rest", "Graze"), "north"),
    "lion":         (7, OPEN,   4, ("HuntingGround", "Rest", "Water"), "south"),
    "hyena":        (7, OPEN,   4, ("HuntingGround", "Rest", "Water"), None),
    "rhinoceros":   (6, OPEN,   4, ("Graze", "Rest", "Water"), "south"),
    "coyote":       (7, None,  10, ("HuntingGround", "Rest", "Water"), None),
}
SAME_GAP, OTHER_GAP, CLUSTER_R = 1800.0, 900.0, 600.0
COLORS = ("1073698048", "1107252480")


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
    for s, (n, hab, maxd, _, bias) in SPECIES.items():
        c = [i for i, p in enumerate(pool) if d[i] <= maxd and (hab is None or p[0] in hab)]
        key = lambda i: (d[i], -pool[i][3] if bias == "north" else pool[i][3] if bias == "south" else 0, i)
        cands[s] = sorted(c, key=key)
    for rnd in range(max(v[0] for v in SPECIES.values())):
        for s, (n, *_rest) in SPECIES.items():
            if len(picked[s]) >= n:
                continue
            for i in cands[s]:
                pt = (pool[i][2], pool[i][3])
                if all(dist(pt, (x, z)) >= (SAME_GAP if o == s else OTHER_GAP) for o, x, z in seeds):
                    seeds.append((s, *pt)); picked[s].append(i); break
    waters = [p for p in pool if p[1] == "Water"]
    for s, (n, hab, maxd, names, _) in SPECIES.items():
        lines = ['<?xml version="1.0" encoding="UTF-8"?>', "<territory-type>"]
        for t, i in enumerate(picked[s]):
            sx, sz = pool[i][2], pool[i][3]
            near = sorted((j for j, p in enumerate(pool) if j != i and d[j] <= max(maxd, 8)
                           and p[1] != "Water" and dist((p[2], p[3]), (sx, sz)) <= CLUSTER_R),
                          key=lambda j: (dist((pool[j][2], pool[j][3]), (sx, sz)), j))
            pts = [i] + near[:4]
            zones = []
            for k, j in enumerate(pts):
                nm = names[0] if k % 2 == 0 else names[1]
                if k == len(pts) - 1 and len(pts) > 2 and names[2] != "Water":
                    nm = names[2]
                zones.append((nm, pool[j][2], pool[j][3], min(max(pool[j][4], 100), 200)))
            if names[2] == "Water":
                w = min(waters, key=lambda p: dist((p[2], p[3]), (sx, sz)))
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
