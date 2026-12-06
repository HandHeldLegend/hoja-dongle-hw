"""Find floating islands in a print-pose STL: regions of a layer that touch
nothing in the layer below (they would start printing in mid-air).

usage: python islands.py out/dongle_shell_print.stl [layer_mm]
"""
import sys

import numpy as np
import trimesh
from shapely.ops import unary_union


def find_islands(path, layer=0.2, reach=0.25):
    mesh = trimesh.load(path)
    zmax = mesh.bounds[1][2]
    heights = np.arange(layer / 2, zmax, layer)
    sections = mesh.section_multiplane([0, 0, 0], [0, 0, 1], heights)
    islands, below = [], None
    for z, sec in zip(heights, sections):
        polys = list(sec.polygons_full) if sec is not None else []
        if below is not None:
            support = below.buffer(reach)  # what the next layer can step out onto
            for p in polys:
                if not p.intersects(support):
                    c = p.centroid
                    islands.append((round(z, 2), round(c.x, 2), round(c.y, 2), round(p.area, 3)))
        below = unary_union(polys) if polys else None
    return islands


if __name__ == "__main__":
    layer = float(sys.argv[2]) if len(sys.argv) > 2 else 0.2
    found = find_islands(sys.argv[1], layer)
    print(f"{len(found)} island(s)")
    for z, x, y, a in found:
        print(f"  z={z} mm  at ({x}, {y})  area {a} mm^2")
