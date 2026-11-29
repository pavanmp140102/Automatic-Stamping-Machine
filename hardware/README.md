# Hardware

Mechanical design files for the Automatic Stamping Machine, made in **Autodesk Inventor** in 2021.

```
hardware/
├── cad/          Inventor parts (.ipt) and assemblies (.iam): 44 files
├── remodel/      STEP remodels of the two missing parts, plus the script that generates them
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

Two parts referenced by the assemblies were never archived: `circle final partttttttt.ipt` (the crank disc) and `nylon rod.ipt`. Inventor will report them as unresolved until they are restored. Remodels are in [`remodel/`](remodel/README.md) as STEP files, with instructions for saving them back as `.ipt` files in Inventor.

`Standard (in).iam` is Inventor's built-in template, not a project file.

Renders of these models are in [`docs/images/`](../docs/images/) (`3d-*.png`), and the design write-up is in [`docs/05-virtual-implementation.md`](../docs/05-virtual-implementation.md).

## Laser-cut parts

The DXF files in `laser-cut/` are the 2D profiles that the acrylic links and discs were cut from (5 mm acrylic sheet; see the bill of materials in the docs). Names like `10cm link`, `mid link` and `back link` refer to the stamping-linkage members, `circle.dxf` is the Ø100 mm crank disc (Ø6 mm crank-pin hole 40 mm off-centre), and `discs.dxf` is a Ø50 mm disc with a Ø7 mm centre hole.

## Wanted

- **STEP export** of the top-level assemblies, so the model can be opened without Inventor (FreeCAD, Fusion, Onshape, etc.).
