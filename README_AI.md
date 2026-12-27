# Rebuilding the hardware adapters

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
