"""Rebuild the two Inventor parts that are missing from hardware/cad/.

The assemblies reference `circle final partttttttt.ipt` and `nylon rod.ipt`,
but neither file survived. This script regenerates them as STEP files from the
best surviving evidence; see hardware/remodel/README.md for the sources
and how to bring them back into Inventor.

Usage (needs CadQuery: `pip install cadquery`):

    python remodel_missing_parts.py            # writes the STEP files next to this script

All dimensions are in millimetres. Edit the constants below and re-run.
"""

from pathlib import Path

import cadquery as cq

OUT = Path(__file__).resolve().parent

# --- Crank disc ("circle final partttttttt") -------------------------------
# Profile taken from hardware/laser-cut/circle.dxf (the shape that was actually
# laser-cut): Ø100 disc with a Ø6 crank-pin hole whose centre is 40 mm off-axis.
# Thickness = 5 mm acrylic sheet (BOM item 06/07).
DISC_DIAMETER = 100.0
DISC_THICKNESS = 5.0
CRANK_PIN_HOLE_DIAMETER = 6.0
CRANK_PIN_OFFSET = 40.0

# --- Nylon rod ("nylon rod") ------------------------------------------------
# BOM item 22: nylon rod, Ø20 mm x 40 mm. (Item 04, Ø8 x 200 mm, is the
# conveyor roller and is not part of the stamping assemblies.)
ROD_DIAMETER = 20.0
ROD_LENGTH = 40.0


def crank_disc() -> cq.Workplane:
    # Disc lies in the XY plane, centred on the origin, rotating about Z
    # (the motor axis), with the crank-pin hole on +X, matching the DXF.
    return (
        cq.Workplane("XY")
        .circle(DISC_DIAMETER / 2)
        .extrude(DISC_THICKNESS)
        .faces(">Z")
        .workplane()
        .center(CRANK_PIN_OFFSET, 0)
        .hole(CRANK_PIN_HOLE_DIAMETER)
    )


def nylon_rod() -> cq.Workplane:
    # Rod axis along Z, base face on the XY plane.
    return cq.Workplane("XY").circle(ROD_DIAMETER / 2).extrude(ROD_LENGTH)


def main() -> None:
    parts = {
        "circle final partttttttt.step": crank_disc(),
        "nylon rod.step": nylon_rod(),
    }
    for name, part in parts.items():
        path = OUT / name
        cq.exporters.export(part, str(path))
        bb = part.val().BoundingBox()
        print(f"{path.name}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, "
              f"volume {part.val().Volume() / 1000:.2f} cm^3")


if __name__ == "__main__":
    main()
