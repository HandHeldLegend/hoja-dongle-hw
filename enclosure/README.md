# Dongle enclosure (retro handheld style)

One-piece, screwless cover. The PCB's flat bottom is the bottom of the device. Source: `dongle_enclosure.py` (build123d).

| File | Use |
|---|---|
| `out/dongle_shell_print.stl` | **FDM (PLA/PETG): print this one.** Already face-down on its flat top. |
| `out/dongle_shell_resin.stl` | Resin version (tighter fits, `--resin`), in normal orientation. |
| `out/dongle_shell.stl` / `.step` | FDM part in normal orientation, for viewing or CAD. |
| `out/dongle_shell_slim_print.stl` | **Slim variant (FDM)**, print-ready and face-down. Same clip, but square openings let you press the tactile switches directly instead of flexure buttons. |
| `out/dongle_shell_slim_resin.stl` / `out/dongle_shell_slim.step` | Slim variant for resin, and as CAD. |

Outside size 33.8 x 47.2 x 7.9 mm. The D-pad and A sit flush with the face, each inside a 0.9 mm deep well. Slim variant: 33.8 x 47.2 x 6.5 mm, with the switch actuators 0.6 mm below the top surface.

## Fitting the PCB (no tools)
1. Tilt the PCB about 10 deg with the USB-C end up, and slide that end into the USB end wall. The PCB edge goes into a groove, and the receptacle's steel shell sits in a pocket behind a 1.0 mm front skin.
2. Swing the RM2 end up until it clicks behind the latch, a section of the RM2-end wall that flexes on a thinned strip of the top surface (like the buttons).
3. To remove it, push the latch section of the wall outward with a thumbnail. The RM2 end drops out and the PCB slides free of the groove.

Alignment: two pins at the RM2-end holes, a short cone-tipped peg at the USB-end hole (it is close enough to the swing-in pivot to rise straight onto the peg), and side ribs near the USB end that close the side gap to 0.05 mm.

What holds the PCB:
- Pulling the cable: the end wall wraps around the connector.
- Pushing the cable in: two pins and the far wall.
- Button presses: the latch hook and the USB-end groove.
- Three bosses stop the PCB from the top.

## Printing
**FDM.** Print the `*_print.stl` files as exported: face-down on the flat top, with **no supports and no brim**. Everything else (walls, pillars, pins, peg, boot tube, latch) grows straight up from the top. The only overhangs are narrow engraved grooves, the 1 mm button wells, and ledges under 0.75 mm, all of which bridge cleanly.

To check a print file for anything that would start in mid-air:
```
python enclosure/islands.py enclosure/out/dongle_shell_print.stl
```

**Resin.** Run `python dongle_enclosure.py --resin` (add `--slim` for the slim version). Use a tough or ABS-like resin. Standard resin is too brittle for the latch and button flexures. Put the supports on the inside surfaces. The thin LED windows glow well through resin.

## Tuning (top of the script)
- `SW_GAP`: button gap over the switch (0.2 mm FDM, 0.15 mm resin). Lower it if a button feels mushy, raise it if a button is always pressed.
- `WELL_D`, `WELL_W`, `FLEX_T`: button well depth and width, and the thickness of the tongue hinge.
- `LATCH_HOOK`: how far the latch reaches under the PCB (0.5 mm).
- `USB_SKIN`: wall in front of the USB-C receptacle (1.0 mm, with about 1.5 mm of plug clearance available).
- `LED_SKIN`: top thickness over the LEDs (0.6 mm).
- The boot button guide tube ends 0.3 mm above the switch (`BOOT_TUBE_GAP`) and has a 1.4 mm hole.

## Regenerate
```
pip install build123d pyvista
kicad-cli pcb export step --subst-models -f -o enclosure/board.step hoja-dongle.kicad_pcb
python enclosure/dongle_enclosure.py --check            # FDM build + interference/overhang checks
python enclosure/dongle_enclosure.py --resin --check    # resin build
python enclosure/dongle_enclosure.py --slim --check     # slim direct-press build (add --resin for resin)
python enclosure/render.py                              # preview PNGs in renders/
```
