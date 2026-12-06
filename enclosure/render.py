"""Render preview PNGs of the enclosure (needs pyvista)."""
import os
import numpy as np
import pyvista as pv
from build123d import import_step, export_stl, Pos
from dongle_enclosure import PCB_BOT, PCB_H, PCB_T

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, REN = os.path.join(HERE, "out"), os.path.join(HERE, "renders")
os.makedirs(REN, exist_ok=True)
board_stl = os.path.join(OUT, "board_placed.stl")
if os.path.exists(os.path.join(HERE, "board.step")):
    export_stl(Pos(-114.9, 47.7, PCB_BOT) * import_step(os.path.join(HERE, "board.step")), board_stl)

shell = pv.read(os.path.join(OUT, "dongle_shell.stl"))
printed = pv.read(os.path.join(OUT, "dongle_shell_print.stl"))
board = pv.read(board_stl) if os.path.exists(board_stl) else None
SHELL, PCB = "#c2beb2", "#2e6b3a"


def shot(name, meshes, view, clip=None, bed=False, parallel=False):
    p = pv.Plotter(off_screen=True, window_size=(1400, 1100))
    p.set_background("white")
    for m, color in meshes:
        if clip is not None:
            m = m.clip(normal=clip[0], origin=clip[1])
        p.add_mesh(m, color=color, specular=0.2)
    if bed:
        p.add_mesh(pv.Plane(center=(0, 0, -0.05), i_size=70, j_size=70), color="#d9d9e0")
    p.camera_position = view
    if parallel:
        p.enable_parallel_projection()
    p.enable_anti_aliasing()
    p.screenshot(os.path.join(REN, name))
    p.close()


fitted = [(shell, SHELL)] + ([(board, PCB)] if board else [])
shot("iso.png", [(shell, SHELL)], [(60, -90, 80), (0, 0, 3), (0, 0, 1)])
shot("top.png", [(shell, SHELL)], [(0, 0, 120), (0, 0, 0), (0, 1, 0)], parallel=True)
shot("usb_end.png", fitted, [(25, 75, 25), (0, 22, 3.5), (0, 0, 1)])
shot("latch_end.png", [(shell, SHELL)], [(30, -80, 20), (0, -22, 3), (0, 0, 1)])
shot("underside.png", fitted, [(50, -70, -80), (0, 0, 3), (0, 0, 1)])
# side sections at x=0 (USB pocket, groove, latch hook) and x=9.35 (boot tube)
shot("section_center.png", fitted, [(-120, 0, 4), (0, 0, 4), (0, 0, 1)],
     clip=((-1, 0, 0), (0, 0, 0)), parallel=True)
shot("section_boot.png", fitted, [(-60, 4, 4), (9.35, 4, 4), (0, 0, 1)],
     clip=((-1, 0, 0), (9.35, 0, 0)))
shot("section_switch.png", fitted, [(0, -80, 4), (8, -10.3, 4), (0, 0, 1)],
     clip=((0, -1, 0), (0, -10.3, 0)))
if board:
    # insertion: USB end in the groove, RM2 end swung down 12 deg
    pivot = np.array([0, PCB_H / 2, PCB_BOT])
    tilted = board.rotate_x(12, point=pivot, inplace=False)
    shot("insert.png", [(shell, SHELL), (tilted, PCB)], [(-120, 0, -10), (0, 0, 2), (0, 0, 1)],
         clip=((-1, 0, 0), (0.5, 0, 0)), parallel=True)
shot("print_pose.png", [(printed, "#e0a050")], [(110, -70, 45), (0, 0, 15), (0, 0, 1)], bed=True)
print("ok")
