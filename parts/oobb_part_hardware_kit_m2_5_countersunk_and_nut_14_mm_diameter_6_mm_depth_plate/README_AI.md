# Rebuild M2.5 two-sided joint

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate`

Input | Value
---|---
`kind` | `kit`
`code` | `m2_5_countersunk_and_nut`
`diameter` | `14`
`depth` | `6`
`mount` | `plate`
`note` | `Print both adapters and two caps. Supply the screw, nut and plate separately.`
`hardware.plate.identity_source` | `https://github.com/oomlout/oomlout_oobb_part_plate_version_5/tree/main/parts/oobb_part_plate_basic_3_width_3_height_6_depth`
`hardware.plate.original` | `3dpr_solidcraft.stl`
`hardware.screw.original` | `three_d_model/model_display.glb`
`hardware.nut.identity_source` | `https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m2_5`
`hardware.nut.original` | `three_d_model/model_display.glb`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad', 'part_2/3dpr.scad', 'part_3/3dpr.scad', 'part_4/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Inspect the recess, sleeve depth and thread path through the assembled stack. Keep the screw and nut references paired. Check the screw head and nut across flats before printing. The seat and nut holder belong on opposite sides.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [First of 4 indexed pieces](part_1/)
<!-- workshop:end -->

Edit the [part definition](../../config/part_details/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/working.yaml) and run `python action_make_all.py --slice` in the [project root](../../README_AI.md). Review both the mesh and the plate preview after dimensional changes.

[Populated source](../../parts_source/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/working.yaml) · [Materialised record](working.yaml) · [Piece records](pieces.json)
