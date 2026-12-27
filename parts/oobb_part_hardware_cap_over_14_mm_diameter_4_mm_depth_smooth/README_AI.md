# Rebuild 12 mm over-cap

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_hardware_cap_over_14_mm_diameter_4_mm_depth_smooth/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_hardware_cap_over_14_mm_diameter_4_mm_depth_smooth/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_hardware_cap_over_14_mm_diameter_4_mm_depth_smooth`

Input | Value
---|---
`kind` | `cap`
`code` | `over`
`diameter` | `14`
`depth` | `4`
`mount` | `smooth`
`roof_thickness` | `1`
`fit_taper` | `0.075`
`wall_thickness` | `1`
`archive` | `oobb_part_oomlout_oobb_hardware_screw_nut_adapter_cap_1_width_1_height_12_diameter_3_mm_depth_over_size_12_diameter_extra`
`note` | `Print roof down. The opening narrows from 12.15 to 11.85 mm. Test the friction fit before fitting a fastener.`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_hardware_cap_over_14_mm_diameter_4_mm_depth_smooth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_hardware_cap_over_14_mm_diameter_4_mm_depth_smooth` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Inspect the recess, sleeve depth and thread path through the assembled stack. Keep the screw and nut references paired.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [First of 1 indexed pieces](part_1/)
<!-- workshop:end -->

Edit the [part definition](../../config/part_details/oobb_part_hardware_cap_over_14_mm_diameter_4_mm_depth_smooth/working.yaml) and run `python action_make_all.py --slice` in the [project root](../../README_AI.md). Review both the mesh and the plate preview after dimensional changes.

[Populated source](../../parts_source/oobb_part_hardware_cap_over_14_mm_diameter_4_mm_depth_smooth/working.yaml) · [Materialised record](working.yaml) · [Piece records](pieces.json)
