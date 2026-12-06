"""
HOJA dongle - retro handheld style, one-piece screwless enclosure (build123d).

A single printed cover; the PCB's flat bottom is the bottom of the device.

Fitting the PCB (no tools):
  1. Tilt the PCB (~10 deg), USB-C end up, and slide that end into the USB
     end wall: the PCB edge goes into a groove and the USB-C receptacle's
     steel shell sits countersunk in a pocket behind a 1.0 mm front skin.
  2. Swing the RM2 end up until it clicks behind the latch. The latch is a
     flexure like the buttons: a section of the RM2-end wall hinged from a
     thinned strip of the top surface.
  3. To remove, push the latch section of the wall outward; the RM2 end
     drops out and the PCB slides free of the groove.
Two pins at the RM2-end holes and a short tapered peg at the USB-end hole
locate the PCB; bosses stop it from the top and side ribs close the gaps.
Buttons: cantilever tongues whose flat underside sits just above the tactile
switch actuator; each tongue is a recessed well with the D-pad / A cap flush
with the face. --slim instead drops the tongues for square openings so the
switches are pressed directly, and lowers the top to just above the RM2.

Printing (FDM): print out/*_print.stl, which lies face-down on the flat top.
Everything else (walls, bosses, pins, boot tube, latch) grows straight up from
it, so no supports are needed; the only overhangs are narrow engraved grooves
and ledges under 0.75 mm. Check with: python islands.py out/<file>_print.stl
Printing (resin): run with --resin for tighter fits and use a tough/ABS-like
resin; slice out/*_resin.stl with supports on the inside.

Coordinates: origin at PCB centre, +Y towards the USB-C end, Z=0 is the
bottom rim. KiCad -> here: x = kx - 114.9, y = 47.7 - ky.

Run:  python dongle_enclosure.py [--slim] [--resin]          -> out/*.step, *.stl
      python dongle_enclosure.py [--slim] [--resin] --check  -> also interference
                                                                and overhang checks
"""
import os
import sys

from build123d import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
RESIN = "--resin" in sys.argv
SLIM = "--slim" in sys.argv  # low-profile variant: direct-press switch openings

# ---------------------------------------------------------------- PCB ----
PCB_W, PCB_H, PCB_R, PCB_T = 30.0, 44.0, 5.0, 1.6
HOLES = [(-11.0, -18.25, 3.0), (11.0, -18.25, 3.0), (-10.67, 19.43, 2.5)]
PINNED = [True, True, False]  # USB-end hole gets a short tapered peg instead
SW = [(-11.25, -10.3), (11.25, -10.3)]  # KSC2TE tactile switches
SW_TOP = 5.1  # actuator top above PCB bottom
LEDS = [(-11.25, -3.05), (11.25, -3.05)]  # SK6805-EC15
BOOT = (9.35, 3.75)  # 1TS026A bootloader switch
BOOT_TOP = 2.12  # its top above PCB bottom
USB_ZC = 2.86  # receptacle centre above PCB bottom
USB_FRONT = 22.28  # receptacle steel shell front (y)
USB_SHELL_W, USB_SHELL_Z = 8.94, (1.09, 4.86)  # width, z span above PCB bottom

# -------------------------------------------------------- enclosure ----
FIT = 0.2 if RESIN else 0.3  # PCB long edge to wall gap
FIT_END = 0.2  # PCB edge to RM2-end wall (latch side)
WALL = 1.6
PCB_BOT = 0.8  # PCB bottom recessed this far up from the rim
SW_GAP = 0.15 if RESIN else 0.2  # air gap tongue underside -> switch actuator
PIN_CLR = 0.12 if RESIN else 0.2  # radial pin clearance in the PCB holes
TOP_T = 1.2 if SLIM else 1.8
R_SMALL, R_BIG = 1.5, 8.0  # outer corners (big one is bottom-right, DMG style)
TOP_FILLET = 0.5
BOSS_R = 2.0
USB_PEG_H, USB_PEG_STRAIGHT = 0.6, 0.25  # tapered peg at the USB-end hole
RIB_Y, RIB_CLR = 17.0, 0.05  # USB-end side ribs: position, gap to PCB edge

# USB end: PCB edge groove + countersunk receptacle
GROOVE_IN = 0.4  # wall face overlaps the PCB edge by this (the groove depth)
USB_SKIN = 1.0  # wall in front of the receptacle (< ~1.5 mm plug clearance)
USB_POCKET_CLR = 0.1
USB_CUT_W, USB_CUT_H = 9.2, 3.6  # plug-shell opening through the skin
USB_COUNTERSINK = 0.4

# RM2 end: latch flexure
LATCH_W = 9.0  # finger width (x)
LATCH_HINGE_Y = -17.0 if SLIM else -18.5  # where the thinned top strip joins the top
LATCH_HOOK = 0.5  # how far the hook reaches under the PCB edge
LATCH_THIN = TOP_T - 0.8  # top strip thinned from inside -> 0.8 mm flexure
LATCH_SLOT = 0.6

# slim variant: square opening around each 6.26 mm switch body
SW_CUT = 6.26 + 2 * 0.25

PCB_TOP = PCB_BOT + PCB_T
# underside of the top: just above the switch actuators, or (slim) just above
# the RM2 with the switch bodies poking through openings
SLIM_CEIL = 4.5  # above PCB bottom; RM2 is 4.34
ZF = PCB_BOT + (SLIM_CEIL if SLIM else SW_TOP + SW_GAP)
H = ZF + TOP_T  # overall height (without button caps)

XW = PCB_W / 2 + FIT  # long inner wall faces (x = +-XW)
Y_END = -(PCB_H / 2 + FIT_END)  # RM2-end inner wall face
Y_USB_IN = PCB_H / 2 - GROOVE_IN  # USB-end inner wall face (outside the groove)
Y_USB_OUT = USB_FRONT + USB_POCKET_CLR + USB_SKIN  # USB-end outer face
Y_BOT_OUT = Y_END - WALL  # RM2-end outer face
OUT_W = 2 * (XW + WALL)
OUT_H = Y_USB_OUT - Y_BOT_OUT
OUT_YC = (Y_USB_OUT + Y_BOT_OUT) / 2

# flexure tongues (right side; left is mirrored)
TONGUE_X0, TONGUE_X1 = 2.5, 14.7  # hinge line .. free tip
TONGUE_Y0, TONGUE_Y1 = -14.2, -5.8
SLOT = 0.6
WELL_D, WELL_W = 0.9, 1.0  # button well (moat around each cap): depth, width
FLEX_T = 0.9  # tongue hinge thickness (thinned from inside)

# LED light windows: top is thinned to this from below
LED_SKIN = 0.6
LED_POCKET_D = 3.0

BOOT_HOLE_D = 1.4
BOOT_TUBE_D = 3.2
BOOT_TUBE_GAP = 0.3  # tube end above the boot switch

CENTER_MIN = (Align.CENTER, Align.CENTER, Align.MIN)


def rrect(w, h, r, r_br=None):
    """Rounded rectangle Face centred on origin; optional different
    bottom-right radius."""
    f = Rectangle(w, h).face()
    if r_br:
        br = [v for v in f.vertices() if v.X > 0 and v.Y < 0]
        f = f.fillet_2d(r_br, br)
    corners = [v for v in f.vertices()
               if abs(abs(v.X) - w / 2) < 1e-6 and abs(abs(v.Y) - h / 2) < 1e-6]
    return f.fillet_2d(r, corners)


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, z0) * Box(x1 - x0, y1 - y0, z1 - z0, align=CENTER_MIN)


def prism_y(pts_yz, x0, x1):
    """Extrude a YZ profile along X from x0 to x1."""
    prof = Plane.YZ * Polygon(*pts_yz, align=None)
    return Pos((x0 + x1) / 2, 0, 0) * extrude(prof, amount=(x1 - x0) / 2, both=True)


def stadium_y(y, zc, w, h):
    """Stadium face in the XZ plane at height y, centred on (0, zc)."""
    pl = Plane(origin=(0, y, zc), x_dir=(1, 0, 0), z_dir=(0, 1, 0))
    return pl * SlotCenterToCenter(w - h, h)


def make_shell():
    outer = Pos(0, OUT_YC, 0) * extrude(rrect(OUT_W, OUT_H, R_SMALL, R_BIG), H)
    top_edges = outer.edges().group_by(Axis.Z)[-1]
    outer = outer.chamfer(TOP_FILLET, None, top_edges)  # sits on the bed
    outer = outer.chamfer(0.4, None, outer.edges().group_by(Axis.Z)[0])
    cav_h = Y_USB_IN - Y_END
    shell = outer - Pos(0, (Y_USB_IN + Y_END) / 2, -1) * extrude(
        rrect(2 * XW, cav_h, PCB_R + FIT), ZF + 1)

    # --- USB end: PCB edge groove + countersunk receptacle pocket ---
    groove = Pos(0, 0, PCB_BOT - 0.1) * extrude(
        rrect(PCB_W + 0.2, PCB_H + 0.2, PCB_R + 0.1), PCB_T + 0.25)
    shell -= groove & box(-20, 20, 15, Y_USB_IN + 1, -5, 20)
    # 45 deg lead-in on the groove's lower lip so the PCB can rock in
    lead, cyc, cr = 0.3, (Y_USB_IN + Y_END) / 2, PCB_R + FIT
    lip = loft([Pos(0, cyc, PCB_BOT - 0.1 - lead) * rrect(2 * XW, cav_h, cr),
                Pos(0, cyc, PCB_BOT - 0.1) * rrect(2 * (XW + lead), cav_h + 2 * lead, cr + lead)])
    shell -= lip & box(-20, 20, 15, Y_USB_IN + 1, -5, 20)
    pw = USB_SHELL_W + 2 * USB_POCKET_CLR
    shell -= box(-pw / 2, pw / 2, Y_USB_IN - 1, USB_FRONT + USB_POCKET_CLR,
                 PCB_BOT + USB_SHELL_Z[0] - USB_POCKET_CLR, PCB_BOT + USB_SHELL_Z[1] + 0.2)
    if SLIM:  # the receptacle is taller than the slim ceiling: pocket the top over it
        shell -= box(-pw / 2, pw / 2, 13.9, Y_USB_IN, ZF - 0.1, PCB_BOT + USB_SHELL_Z[1] + 0.1)
    # plug opening through the front skin, with a countersink outside
    zc = PCB_BOT + USB_ZC
    shell -= extrude(stadium_y(USB_FRONT, zc, USB_CUT_W, USB_CUT_H), amount=USB_SKIN + 1)
    cs = USB_COUNTERSINK
    shell -= loft([stadium_y(Y_USB_OUT - cs, zc, USB_CUT_W, USB_CUT_H),
                   stadium_y(Y_USB_OUT + 0.01, zc, USB_CUT_W + 2 * cs + 0.02,
                             USB_CUT_H + 2 * cs + 0.02)])

    # --- bosses stop the PCB top at the mounting holes; pins locate it ---
    for (x, y, d), pinned in zip(HOLES, PINNED):
        shell += Pos(x, y, PCB_TOP) * Cylinder(BOSS_R, ZF - PCB_TOP + 0.01, align=CENTER_MIN)
        if pinned:
            pin_h = PCB_T - 0.4
            pin = Pos(x, y, PCB_TOP - pin_h) * Cylinder(d / 2 - PIN_CLR, pin_h + 0.01,
                                                        align=CENTER_MIN)
            shell += pin.chamfer(0.3, None, pin.edges().group_by(Axis.Z)[0])
        else:
            # short cone-tipped peg: this hole is ~2 mm from the swing-in pivot,
            # so it rises almost vertically onto the peg in the last few degrees
            r = d / 2 - PIN_CLR
            shell += Pos(x, y, PCB_TOP - USB_PEG_STRAIGHT) * Cylinder(
                r, USB_PEG_STRAIGHT + 0.01, align=CENTER_MIN)
            shell += Pos(x, y, PCB_TOP - USB_PEG_H) * Cone(
                0.5, r, USB_PEG_H - USB_PEG_STRAIGHT, align=CENTER_MIN)

    # side ribs near the USB end close the PCB-to-wall gap (they run along
    # the swing-in direction, so they don't block it)
    for s in (+1, -1):
        rx0, rx1 = sorted((s * (PCB_W / 2 + RIB_CLR), s * (XW + 0.1)))
        rib = box(rx0, rx1, RIB_Y - 0.6, RIB_Y + 0.6, 0, ZF + 0.01)
        shell += rib.chamfer(XW - PCB_W / 2 - RIB_CLR - 0.01, None,
                             rib.edges().filter_by(Axis.Y).group_by(Axis.Z)[0]
                             .group_by(Axis.X)[0 if s > 0 else -1])

    # --- RM2 end latch: wall finger hinged from a thinned top strip ---
    lx = LATCH_W / 2
    for s in (+1, -1):
        x0, x1 = sorted((s * lx, s * (lx + LATCH_SLOT)))
        shell -= box(x0, x1, Y_BOT_OUT - 1, LATCH_HINGE_Y, -1, H + 1)
        shell -= Pos(s * (lx + LATCH_SLOT / 2), LATCH_HINGE_Y, -1) * Cylinder(
            0.5, H + 2, align=CENTER_MIN)
    shell -= box(-lx, lx, Y_END + 0.3, LATCH_HINGE_Y, ZF - 1, ZF + LATCH_THIN)
    # hook under the PCB edge: flat catch at PCB bottom, ramped lead-in
    hook_tip = -PCB_H / 2 + LATCH_HOOK
    shell += prism_y([(Y_END - 0.1, 0.0), (Y_END - 0.1, PCB_BOT),
                      (hook_tip, PCB_BOT), (hook_tip, PCB_BOT - 0.15), (Y_END, 0.0)],
                     -lx + 0.3, lx - 0.3)

    # "rail" line along the top edge
    shell -= Pos(0, Y_USB_OUT - 0.85, H) * Box(OUT_W - 4, 0.4, 0.6)

    # --- retro handheld face ---
    top = H
    bezel_x, bezel_y0, bezel_y1 = 13.4, -4.6, 20.6
    bezel = rrect(2 * bezel_x, bezel_y1 - bezel_y0, 1.0, 5.0)
    by = (bezel_y0 + bezel_y1) / 2
    # slim: the screen stops short of the USB-C pocket under the top
    sy0, sy1 = (1.0, 13.0) if SLIM else (1.0, 16.0)
    screen = rrect(15.0, sy1 - sy0, 0.6)
    # thin outline grooves (a wide recess would be a bridge right above the bed)
    for f, cy in ((bezel, by), (screen, (sy0 + sy1) / 2)):
        ring = extrude(f, 1) - extrude(offset(f, -0.5), 1)
        shell -= Pos(0, cy, top - 0.3) * ring

    # LED light windows: thin skin from underneath
    for x, y in LEDS:
        depth = (TOP_T - 0.3) - LED_SKIN
        shell -= Pos(x, y, ZF - 0.01) * Cylinder(LED_POCKET_D / 2, depth + 0.01, align=CENTER_MIN)

    # bootloader: guide tube down to just above the switch, paperclip hole
    tube_bot = PCB_BOT + BOOT_TOP + BOOT_TUBE_GAP
    shell += Pos(*BOOT, tube_bot) * Cylinder(BOOT_TUBE_D / 2, ZF - tube_bot + 0.01, align=CENTER_MIN)
    shell -= Pos(*BOOT, tube_bot - 1) * Cylinder(BOOT_HOLE_D / 2, H, align=CENTER_MIN)

    if SLIM:
        # direct-press: square openings around the switch bodies
        for x, y in SW:
            hole = Pos(x, y, ZF - 0.1) * extrude(rrect(SW_CUT, SW_CUT, 0.6), TOP_T + 1)
            shell -= hole
            shell -= loft([Pos(x, y, top - 0.3) * rrect(SW_CUT, SW_CUT, 0.6),
                           Pos(x, y, top + 0.01) * rrect(SW_CUT + 0.62, SW_CUT + 0.62, 0.91)])
    else:
        shell = add_button_tongues(shell, top)

    # Start / Select pills (decorative, shallow) on the latch strip
    for px in (-2.1, 2.1):
        pill = Pos(px, -20.2) * Rot(0, 0, 25) * SlotCenterToCenter(2.6, 1.2)
        shell -= Pos(0, 0, top - 0.2) * extrude(pill, 1)

    # speaker grille (engraved diagonal slots, bottom right)
    for i in range(4):
        g = Pos(6.6 + 1.5 * i, -18.6) * Rot(0, 0, 60) * SlotCenterToCenter(3.4, 0.8)
        shell -= Pos(0, 0, top - 0.4) * extrude(g, 1)

    return shell


def add_button_tongues(shell, top):
    """Flexure tongues over the switches. The tongue stays flush with the face
    (it prints on the bed); the D-pad / A cap is the part of the tongue inside a
    recessed moat (the well). The hinge side is thinned from inside to FLEX_T so
    it flexes like a thin tongue while the cap region stays stiff."""
    ty = (TONGUE_Y0 + TONGUE_Y1) / 2
    tl = TONGUE_Y1 - TONGUE_Y0
    cy = SW[0][1]
    arm, span = 2.5, 6.6
    caps = {-1: Pos(-10.85, cy) * (Rectangle(span, arm) + Rectangle(arm, span)),  # D-pad
            +1: Pos(10.9, cy) * Circle(3.0)}  # A
    for s in (+1, -1):
        x0, x1 = sorted((s * TONGUE_X0, s * TONGUE_X1))
        tongue_rect = Pos((x0 + x1) / 2, ty) * Rectangle(x1 - x0, tl)
        # U slot: the tip side runs out to the side wall's inner face
        sx0, sx1 = (x0, XW) if s > 0 else (-XW, x1)
        slot = Pos((sx0 + sx1) / 2, ty, ZF - 0.1) * Box(sx1 - sx0, tl + 2 * SLOT, TOP_T + 1,
                                                       align=CENTER_MIN)
        tongue = Pos((x0 + x1) / 2, ty, ZF - 0.2) * Box(x1 - x0, tl, TOP_T + 1.2, align=CENTER_MIN)
        shell -= slot - tongue
        # stress relief at the hinge ends of the slot
        for y in (TONGUE_Y1 + SLOT / 2, TONGUE_Y0 - SLOT / 2):
            shell -= Pos(s * TONGUE_X0, y, ZF - 0.1) * Cylinder(0.45, TOP_T + 1, align=CENTER_MIN)
        cap = caps[s]
        # the well: a moat around the cap, recessed from the face
        moat = (offset(cap, WELL_W) - cap) & tongue_rect
        shell -= Pos(0, 0, top - WELL_D) * extrude(moat, 1)
        # thin the hinge side from inside (away from the cap region)
        flex = tongue_rect - offset(cap, WELL_W + 0.6)
        shell -= Pos(0, 0, ZF - 1) * extrude(flex, 1 + TOP_T - FLEX_T)
    # D-pad centre dimple
    return shell - Pos(-10.85, cy, top + 0.55) * Sphere(0.9)


def print_pose(part):
    """Flip face-down onto the flat top, then drop to Z=0."""
    p = Rot(180, 0, 0) * part
    bb = p.bounding_box()
    return Pos(-bb.center().X, -bb.center().Y, -bb.min.Z) * p


# ============================================================== CHECK ====
def check(shell):
    board_step = os.path.join(HERE, "board.step")
    if os.path.exists(board_step):
        board = Pos(-114.9, 47.7, PCB_BOT) * import_step(board_step)
        hits = []
        for sol in board.solids():
            r = sol & shell
            v = r.volume if r else 0.0
            if v > 1e-4:
                hits.append((round(v, 3), tuple(round(c, 1) for c in sol.bounding_box().center())))
        print(f"interference: {'none' if not hits else hits}")
    else:
        print("no board.step - export it with kicad-cli pcb export step")

    shells = sum(len(sol.shells()) for sol in shell.solids())
    print(f"solids {len(shell.solids())}, shells {shells} "
          f"({'ok' if shells == 1 else 'SEALED VOID or loose part'})")

    # overhang check in print pose: faces pointing down steeper than 45 deg
    p = print_pose(shell)
    zmin = p.bounding_box().min.Z
    bad = []
    for f in p.faces():
        if f.bounding_box().max.Z - zmin < 0.05:  # on the bed
            continue
        try:
            n = f.normal_at(f.center())
        except Exception:
            continue
        if n.Z < -0.7072:
            bad.append(round(f.area, 2))
    print(f"overhang > 45 deg (excluding bed): {sum(bad):.2f} mm^2 {sorted(bad)[-5:]}")
    bed = sum(f.area for f in p.faces() if f.bounding_box().max.Z - zmin < 0.05)
    print(f"bed contact {bed:.0f} mm^2, print height {p.bounding_box().max.Z:.1f} mm")
    gap = "" if SLIM else f"switch gap = {ZF - (PCB_BOT + SW_TOP):.2f} mm, "
    print(gap +
          f"USB shell front to outer face = {Y_USB_OUT - USB_FRONT:.2f} mm, "
          f"overall {OUT_W:.1f} x {OUT_H:.1f} x {H:.2f} mm"
          )
    if SLIM:
        skin = H - 0.3 - (PCB_BOT + USB_SHELL_Z[1] + 0.1)
        print(f"top skin over the USB-C pocket (under the bezel) = {skin:.2f} mm")
        print(f"switch actuator {H - PCB_BOT - SW_TOP:.2f} mm below the top surface")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    shell = make_shell()
    assert shell.is_valid, "shell"
    name = "dongle_shell" + ("_slim" if SLIM else "") + ("_resin" if RESIN else "")
    export_step(shell, os.path.join(OUT, f"{name}.step"))
    export_stl(shell, os.path.join(OUT, f"{name}.stl"), tolerance=0.01, angular_tolerance=0.1)
    if not RESIN:
        export_stl(print_pose(shell), os.path.join(OUT, f"{name}_print.stl"),
                   tolerance=0.01, angular_tolerance=0.1)
    print(name, "volume", round(shell.volume, 1), "bbox", shell.bounding_box())
    if "--check" in sys.argv:
        check(shell)
