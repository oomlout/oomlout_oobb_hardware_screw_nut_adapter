# Rebuilding the hardware adapters

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/README.md) · [Part notes](parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/README_AI.md) · [Edit inputs](config/part_details/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/working.yaml) · [Resolved record](parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/working.yaml) · [Populated record](parts_source/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/working.yaml)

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

[Layout SCAD](parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/3dpr.scad) · [Layout STL](parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/3dpr.stl) · [Printer project](parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/working.3mf) · [Plate assignments](parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/plates.yaml) · [Assembly PDF](parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/assembly/assembly_instructions.pdf) · [First of 4 indexed pieces](parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

Use the [size selector](readme.md) for printing. This repository preserves the original archive and publishes a smaller active range for fasteners missing from [OOBB cosmetic adapters v5](https://github.com/oomlout/oomlout_oobb_part_cosmetic_nut_screw_adapter_version_5).

## Rebuild

Run from the repository root in the OOBB project_base Python environment. This build uses Python 3.12, oomp, oomp_populate_helper, the [listed dependencies](requirements.txt), OpenSCAD with Manifold support, Blender and Segoe UI on Windows. Use Bambu Studio for slicing and Edge for browser checks. Set OPENSCAD_EXE, BLENDER_EXE or BAMBU_STUDIO_EXE if needed.

```powershell
python -B action_make_all.py --filter m2_5_nut --slice
python -B action_make_all.py --slice --browser --scad
python -B working_validate.py --slice --scad
python -B -m unittest discover -s tests -v
```

The first command is an optional two-design pilot. Use the second command to publish the full set locally. The third checks the published files without rebuilding them. The fourth compares original STL envelopes, nominal nut clearances and the cap taper. The make_all.bat wrapper takes the same flags. A filtered build omits the combined projects, top-level guides and browser tests. Run the full build after changing any joint component. The regular build without flags reuses matching renders and preserves slice results only for unchanged projects.

1. Edit [one definition per ID](config/part_details). The taxonomy list determines the folder. Keep the piece numbers stable. The joint names its source designs and four print instances explicitly.
2. working_populate checks the source, working_oomp_populate writes parts_source, and working_oomp builds the full records and labels under parts.
3. working_scad builds print-oriented meshes and each indexed leaf. The adapter, cap and bridge recipes use the [v5 SCAD conventions](https://github.com/oomlout/oomlout_oobb_part_cosmetic_nut_screw_adapter_version_5/blob/main/working_scad.py). working_3mf publishes each part project and the [combined plate index](output/main/README.md). The four-piece plate includes both copies of the cap.
4. working_render uses the OOBB studio colours and caches Blender views under build. working_assembly publishes individual images, piece records, the joint book, CSV and self-contained viewer. working_readmes builds the selector and [navigation](navigation_oobb/current/README.md). working_archive regenerates the finder and CSV from the original directory names.
5. working_validate checks the source, mesh topology, piece placement, bridge cuts, links, both sets of editable 3MFs, checksums and the joint. The browser test also checks both embedded downloads offline. Printed aliases depend on the external oom.lt index. The PDF links go directly to GitHub.

## Why these sizes

The [comparison snapshot](config/cosmetic.json) records the v5 IDs and revision. Five of the twelve historical fastener types overlap that range. This project supplies the seven others at a common 12 mm flange diameter, paired with the plain 14 mm over-cap. Use the original archive for other diameters, spacers, inset caps and markings. The old working.py, scad.py, original 3MFs and scad_output remain historical material. The active build leaves them in place.

The archive has 4,680 adapter records and 352 caps. Its depth field is the original design parameter. On nut adapters the backing adds 1.5 mm, inset-cap rims add 3 mm and the M6 sleeve can add axial length. An over-cap has a 3 mm skirt and a 1 mm roof. Eight M6 nut models have a 4.5 mm body, a 5 mm deep hex cut about 10.24 mm across flats, and an 8 or 10 mm outer diameter. OpenSCAD reports an empty top-level object for all eight. Use the [v5 M6 nut range](https://github.com/oomlout/oomlout_oobb_part_cosmetic_nut_screw_adapter_version_5) instead.

## Geometry changes and limits

- The screw seats retain the historical bore and mouth radii. The M2.5 cone is 1.4 mm deep. At the original 1 mm depth the example head intersected the plastic even when flush.
- Hex pockets print face down with two closing cuts at 0.2 mm intervals. Pocket depths of 2.2, 3.4 and 4.2 mm allow 0.2 mm over nominal M2.5, M4 and M5 nut heights. Check the slice and remove any support before inserting a nut.
- The M6 locating sleeve measures 5.75 mm across. Screw sleeves extend 3 mm and nut sleeves 1.5 mm. The 4 mm wood screw bore would remove the entire sleeve. The M5 nut bore would leave a wall only 0.125 mm thick. Both use the flat option.
- The common cap retains the original taper. A fitted pair has intentional radial interference of up to 0.075 mm at the roof. The digital check distinguishes this from unintended collisions. Print and check a sample before making multiples.

The [joint source](config/part_details/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/working.yaml) records the upstream plate, screw and nut IDs, original paths and file hashes. The OOMP display models use metres and a Y-up axis. working_fit transforms them into millimetres with Z up. It checks 20 component pairs including the two intentional cap fits. Screw and nut threads are represented by smooth display solids and excluded from collision testing. The model checks axial overlap only. No physical fit, retention or load test has been performed.
