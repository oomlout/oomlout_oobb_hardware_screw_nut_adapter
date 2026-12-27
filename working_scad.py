"""Build replacement adapters with the v5 two-layer nut bridge and legacy seat radii."""
from math import sqrt
import working_bridge
from catalogue import ROOT, records, read_yaml
from working_oomp import write_text
from concurrent.futures import ThreadPoolExecutor
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import trimesh

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compile_mesh(code):
    exe = os.getenv("OPENSCAD_EXE") or shutil.which("openscad") or "C:/Program Files/OpenSCAD (Nightly)/openscad.exe"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root/"part.scad").write_text(code,encoding="utf-8")
        cmd = [exe,"--hardwarnings","--export-format","binstl","-o","part.stl","part.scad"]
        result = subprocess.run(cmd,cwd=root,capture_output=True,timeout=75,
                                creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        if result.returncode or b"ERROR:" in result.stderr or b"WARNING:" in result.stderr:
            raise RuntimeError(result.stderr.decode(errors="replace")[-550:])
        mesh = trimesh.load_mesh(root/"part.stl")
        if not mesh.is_volume:
            mesh.update_faces(mesh.area_faces>0)
            mesh.remove_unreferenced_vertices()
        if not mesh.is_volume:
            raise ValueError("OpenSCAD produced an open mesh")
        return mesh


def get_adapter(**kwargs):
    diameter = kwargs.get("diameter", 12)
    depth = kwargs.get("depth", 1.9)
    seat_radius = kwargs.get("seat_radius", 3.6)
    seat_depth = kwargs.get("seat_depth", 1.9)
    seat_mouth_depth = kwargs.get("seat_mouth_depth", 0)
    bore_radius = kwargs.get("bore_radius", 1.8)
    fastener_type = kwargs.get("fastener_type", "countersunk")
    overhang = kwargs.get("overhang", True)
    bridge_layer = kwargs.get("bridge_layer", 0.2)

    sleeve_depth = kwargs.get("sleeve_depth", 0)
    sleeve_diameter = kwargs.get("sleeve_diameter", 5.75)
    body_depth = kwargs.get("body_depth", depth - sleeve_depth)

    if fastener_type == "nut":
        seat = f"cylinder(h={seat_depth:g}, r={seat_radius:g}, $fn=6);"
    elif seat_mouth_depth:
        cone_depth = seat_depth - seat_mouth_depth
        seat = f"""union() {{
            cylinder(h={cone_depth:g}, r1={bore_radius:g}, r2={seat_radius:g});
            translate([0, 0, {cone_depth - 0.01:g}])
                cylinder(h={seat_mouth_depth + 0.02:g}, r={seat_radius:g});
        }}"""
    else:
        seat = f"cylinder(h={seat_depth:g}, r1={bore_radius:g}, r2={seat_radius:g});"
    if sleeve_depth or (fastener_type == "nut" and overhang):
        # Put the pocket on the bed and any locating sleeve above the flange.
        sleeve = ""
        if sleeve_depth:
            sleeve = f"\n        translate([0, 0, {-sleeve_depth:g}]) cylinder(h={sleeve_depth:g}, d={sleeve_diameter:g});"
        closing_steps = ""
        if fastener_type == "nut" and overhang:
            rectangles = working_bridge.bridge(
                z=seat_depth - body_depth,
                across_flats=sqrt(3) * seat_radius,
                width=2 * bore_radius + 0.4,
                bridge_layer=bridge_layer,
                overhang=overhang,
            )
            # The M6 pocket nearly fills a 12 mm flange. Trim the corners of
            # the rectangular bridge cuts to prevent side holes in the wall.
            if (2 * bore_radius + 0.4) ** 2 + 3 * seat_radius ** 2 >= diameter ** 2:
                clip_z = seat_depth - body_depth - 0.02
                rectangles = f"""
    intersection() {{
        translate([0, 0, {clip_z:g}])
            cylinder(h={2 * bridge_layer + 0.04:g}, r={seat_radius:g}, $fn=6);
        union() {{{rectangles}
        }}
    }}"""
            closing_steps = f"\n    mirror([0, 0, 1]) union() {{{rectangles}\n    }}"
        return f"""translate([0, 0, {body_depth:g}]) rotate([180, 0, 0])
difference() {{
    union() {{
        cylinder(h={body_depth:g}, d={diameter:g});{sleeve}
    }}
    translate([0, 0, {body_depth - seat_depth:g}]) {seat}{closing_steps}
    translate([0, 0, {-sleeve_depth - 1:g}]) cylinder(h={depth + 2:g}, r={bore_radius:g});
}}
"""
    return f"""difference() {{
    cylinder(h={depth:g}, d={diameter:g});
    translate([0, 0, {depth - seat_depth:g}])
        {seat}
    translate([0, 0, -1])
        cylinder(h={depth + 2:g}, r={bore_radius:g});
}}
"""


def get_cap(**kwargs):
    diameter = kwargs.get("diameter", 14)
    depth = kwargs.get("depth", 2.9)
    wall_thickness = kwargs.get("wall_thickness", 1)
    roof_thickness = kwargs.get("roof_thickness", 1)
    fit_taper = kwargs.get("fit_taper", 0.075)

    inner_radius = diameter / 2 - wall_thickness
    # Print closed face down. The original over-cap opens at its wider end.
    return f"""difference() {{
    cylinder(h={depth:g}, d={diameter:g});
    translate([0, 0, {roof_thickness:g}])
        cylinder(h={depth - roof_thickness:g}, r1={inner_radius - fit_taper:g}, r2={inner_radius + fit_taper:g});
}}
"""

def source(d):
    if d["kind"] == "adapter":
        return "$fn=50;\n" + get_adapter(**d)
    if d["kind"] == "cap":
        return "$fn=50;\n" + get_cap(**d)
    raise ValueError(d["kind"])


def individual(spec):
    path = ROOT/"config/part_details"/spec["design"]/"working.yaml"
    return source(read_yaml(path))


def publish(folder, code, bodies):
    folder.mkdir(exist_ok=True,parents=True)
    mesh = compile_mesh(code)
    if mesh.body_count != bodies or abs(mesh.bounds[0,2]) > 1e-5:
        raise ValueError(f"Unexpected mesh at {folder}: {mesh.bounds}")
    target = folder/"3dpr.stl"
    write_text(folder/"3dpr.scad",code)
    mesh.export(target)


def build(item):
    folder,part = item
    d = part["oobb_details"]
    kit = d["kind"] == "kit"
    if kit:
        blocks = []
        for spec, (x,y) in zip(d["printed_pieces"], [(-10,10),(10,10),(-10,-10),(10,-10)],strict=True):
            code = individual(spec)
            leaf = folder/f"part_{spec['index']}"
            publish(leaf,code,1)
            blocks.append(f"translate([{x},{y},0]) {{\n{code}}}\n")
        publish(folder,"".join(blocks),4)
    else:
        publish(folder,source(d),1)
        leaf = folder/"part_1"
        leaf.mkdir(exist_ok=True)
        for name in ("3dpr.scad","3dpr.stl"):
            shutil.copyfile(folder/name,leaf/name)
    return folder.name


def main(**kwargs):
    kwargs.setdefault("filter","")
    kwargs.setdefault("workers",3)
    with ThreadPoolExecutor(max_workers=kwargs["workers"]) as pool:
        print("Compiled",len(list(pool.map(build, records(ROOT,kwargs["filter"])))),"designs")


if __name__=="__main__":
    main()
