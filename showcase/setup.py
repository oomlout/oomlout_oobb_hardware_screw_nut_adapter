"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_hardware_kit_m2_5_countersunk_and_nut_14_mm_diameter_6_mm_depth_plate"


def arrange(**kwargs):
    bench(148,-4.6)
    tools(148,-4.6)
    for key in ("seat","holder","plate","nut","screw","upper","lower"):
        shade="black" if key=="plate" else "steel" if key in ("nut","screw") else "teal"
        mesh(ROOT/"build/showcase"/(key+".stl"),shade,(-25,0,0))
        if key!="upper":mesh(ROOT/"build/showcase"/(key+".stl"),shade,(25,0,0))
    mesh(ROOT/"build/showcase/upper.stl","teal",(51,-22,-4.6),seat=True)
    camera(151,(0,0,3),(.48,-1.55,1.25))
