# M2.5 two-sided joint

<!-- workshop:start -->
[Open assembly guide](https://oomlout.github.io/oomlout_oobb_hardware_screw_nut_adapter/parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Print project](working.3mf) · [Print layout](3dpr.stl)

**Before you print** — Check the screw head and nut across flats before printing. The seat and nut holder belong on opposite sides.

[Recreate this exact design](README_AI.md) · [Project overview](../../readme.md)
<!-- workshop:end -->

[All sizes](../../readme.md) · [Editable P1S project](working.3mf) · [STL](3dpr.stl) · [OpenSCAD](3dpr.scad) · [Plate settings](plates.yaml)

[![M2.5 two-sided joint](3dpr_presentation.png)](3dpr.png)

## Print

Print both adapters and two caps. Supply the screw, nut and plate separately. The P1S project uses black PLA on a 0.4 mm nozzle at 0.2 mm layers. Inspect the slice before printing.

## Parts

- [Screw seat](part_1/README.md) · [Print one](part_1/3dpr.stl) · [Individual project](../oobb_part_hardware_adapter_m2_5_countersunk_12_mm_diameter_6_mm_depth_to_m6/working.3mf)
- [Nut seat](part_2/README.md) · [Print one](part_2/3dpr.stl) · [Individual project](../oobb_part_hardware_adapter_m2_5_nut_12_mm_diameter_3_6_mm_depth_to_flat/working.3mf)
- [Head cap](part_3/README.md) · [Print one](part_3/3dpr.stl) · [Individual project](../oobb_part_hardware_cap_over_14_mm_diameter_4_mm_depth_smooth/working.3mf)
- [Nut cap](part_4/README.md) · [Print one](part_4/3dpr.stl) · [Individual project](../oobb_part_hardware_cap_over_14_mm_diameter_4_mm_depth_smooth/working.3mf)
- Supply one [M2.5 hex nut](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m2_5)
- Supply one [3 x 3 plate, 6 mm](https://github.com/oomlout/oomlout_oobb_part_plate_version_5/tree/main/parts/oobb_part_plate_basic_3_width_3_height_6_depth)
- Supply one [M2.5 x 12 mm screw](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_countersunk_pozidriv_bright_zinc_plated_m2_5_diameter_12_mm_length)

## Assembly

[PDF](assembly/assembly_instructions.pdf) · [Save the offline viewer](https://github.com/oomlout/oomlout_oobb_hardware_screw_nut_adapter/raw/main/parts/oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate/assembly/assembly_instructions.html) · [Inventory](assembly/parts.csv)

The two caps are identical. The example uses a 12 mm countersunk screw measured including its head. Only the screw seat has a sleeve. The guide shows teal prints on a black plate to make the joint easier to see.

### 1. Locate the screw seat

Insert the sleeve in the middle hole of the 6 mm plate. Keep the countersink facing out.

[<img src="assembly/cards/step_01.png" width="480" alt="Locate the screw seat">](assembly/cards/step_01.png)

### 2. Fit the nut underneath

Centre the flat adapter below the hole. Push the M2.5 nut into the hex pocket from below and hold it there.

[<img src="assembly/cards/step_02.png" width="480" alt="Fit the nut underneath">](assembly/cards/step_02.png)

### 3. Join the two sides

Thread the 12 mm screw from above. Check the adapter sits flat and neither end projects beyond its rim.

[<img src="assembly/cards/step_03.png" width="480" alt="Join the two sides">](assembly/cards/step_03.png)

### 4. Fit both caps

Try each cap by hand, open side towards the flange. Stop if a cap binds or touches the hardware.

[<img src="assembly/cards/step_04.png" width="480" alt="Fit both caps">](assembly/cards/step_04.png)

The model places the screw head 0.2 mm below its rim and the tip 0.4 mm inside the opposite rim. The nominal thread overlap is 1.8 mm. Display models omit thread engagement. Check your actual plate thickness, screw length and seated nut before adding caps.

AI-generated CAD illustrations. Physical fit, cap retention and load capacity have not been tested.

[Build information](README_AI.md) · [Indexed files](pieces.json) · [Label](label_oomp.svg)
