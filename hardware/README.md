# Hardware

Mechanical design files for the Automatic Stamping Machine, made in **Autodesk Inventor** in 2021.

```
hardware/
├── cad/          Inventor parts (.ipt) and assemblies (.iam): 44 files
├── laser-cut/    DXF profiles and Inventor parts for the laser-cut acrylic pieces
└── drawings/     2D drawing of the final stamping assembly (DXF)
```

## Opening the models

Open the assemblies in Autodesk Inventor (2021 or later). The assemblies find their parts **by filename** in the same folder, so **don't rename or move files inside `cad/`** or the assemblies will lose their references.

What each assembly contains (from the part references stored inside it):

| Assembly | Contains |
|----------|----------|
| `cad/Final Stamping Assembly.iam` | Final stamping unit: DC motor, motor connector, disc, linkage (`final art 2`), L-clamp |
| `cad/stamping mechanism 2.iam` | Stamping linkage, later iteration (`Prakash Part Final`, `Part4`, `final art 2`, L-clamp, fasteners) |
| `cad/stamping mechanism.iam` | Stamping linkage, first iteration |
| `cad/tott assemblyyyyy.iam` | Wraps `stamping mechanism 2.iam` |
| `cad/ASSEMBLYING.iam` | Frame/support structure: supports, spacers, L-clamps, IR sensor support, nails, nuts, bolts |
| `cad/total Assembly.iam` | `ASSEMBLYING.iam` plus the linkage |
| `cad/assembly prakash part.iam` | DC motor, disc, linkage, nylon rod |

### Missing parts

These two parts are referenced by assemblies but were not in the archived `3d Models.zip`, and no copy has been found. Inventor will report them as unresolved:

- `circle final partttttttt.ipt`, used by `Final Stamping Assembly.iam` and `assembly prakash part.iam`. `circle part  final.ipt` is probably an earlier version of the same disc.
- `nylon rod.ipt`, used by `assembly prakash part.iam` (8 mm nylon rod; see the BOM).

`Standard (in).iam` is Inventor's built-in template, not a project file.

Renders of these models are in [`docs/images/`](../docs/images/) (`3d-*.png`), and the design write-up is in [`docs/05-virtual-implementation.md`](../docs/05-virtual-implementation.md).

## Laser-cut parts

The DXF files in `laser-cut/` are the 2D profiles that the acrylic links and discs were cut from (5 mm acrylic sheet; see the bill of materials in the docs). Names like `10cm link`, `mid link` and `back link` refer to the stamping-linkage members, and `circle`/`discs` are the 7 cm discs.

## Wanted

- **STEP export** of the top-level assemblies, so the model can be opened without Inventor (FreeCAD, Fusion, Onshape, etc.).
