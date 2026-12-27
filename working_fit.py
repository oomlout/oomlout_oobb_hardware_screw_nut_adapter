"""Test the two-sided example against the saved catalogue meshes in mm."""
from itertools import combinations
from math import radians
import numpy as np
import trimesh

from catalogue import ROOT
from working_scad import digest

CACHE = ROOT/"build/studio"


def fitted(folder, d):
    CACHE.mkdir(exist_ok=True,parents=True)
    paths = {p["role"]:folder/(p["source"]+".stl") for p in d["printed_pieces"]}
    for key, item in d["hardware"].items():
        file = ROOT/item["file"]
        if digest(file) != item["sha256"]:
            raise ValueError(file)
        if file.suffix == ".glb":
            # OOMP display GLBs are Y-up in metres, plate STL is Z-up in mm.
            mesh = trimesh.load_mesh(file)
            mesh.apply_scale(1000)
            mesh.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0]))
            file = CACHE/(key+".stl")
            mesh.export(file)
        paths[key] = file
    # Base of plate at zero. Seat faces outward and sleeve projects into the plate.
    poses = dict(plate=("black",0,0), seat=("teal",9,180), holder=("teal",-3.6,0),
                 nut=("steel",-3.4,0), screw=("steel",-3.2,0),
                 upper=("teal",10,180), lower=("teal",-4.6,0))
    return {k:[str(paths[k]),colour,[0,0,z],[angle,0,0]] for k,(colour,z,angle) in poses.items()}


def check(folder,d):
    bodies = {}
    for role,(file,_,xyz,angles) in fitted(folder,d).items():
        mesh = trimesh.load_mesh(file)
        mesh.apply_transform(trimesh.transformations.rotation_matrix(radians(angles[0]), [1,0,0]))
        mesh.apply_translation(xyz)
        if not mesh.is_volume:
            raise ValueError(file)
        bodies[role] = mesh
    report = {}
    for a,b in combinations(bodies,2):
        if (a,b) == ("nut","screw"):
            # Unthreaded catalogue display meshes overlap in the mating thread.
            continue
        key = a+"_"+b
        with np.errstate(invalid="ignore", divide="ignore"):
            overlap = float(abs(bodies[a].intersection(bodies[b],engine="manifold").volume))
        if key in ("seat_upper","holder_lower"):
            if not 2.0 < overlap < 2.2:
                raise ValueError(f"Unexpected taper interference at {key}: {overlap}")
        elif not overlap < .0001:
            raise ValueError(f"Unexpected contact at {key}: {overlap}")
        report[key] = round(overlap,6)
    # Check a further 0.1 mm would contact the cone, excluding free-floating heads.
    test = bodies["screw"].copy().apply_translation([0,0,-.1])
    if bodies["seat"].intersection(test,engine="manifold").volume < .001:
        raise ValueError("Screw head does not bear on seat")
    engagement = bodies["nut"].bounds[1,2] - bodies["screw"].bounds[0,2]
    if not 1.79 < engagement < 1.81:
        raise ValueError("Check the nominal thread overlap")
    return report
