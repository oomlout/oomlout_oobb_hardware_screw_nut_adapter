"""Audit fitted meshes, print projects, assembly books and individual downloads."""
import argparse
import base64
import csv
import json
import math
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import fitz
import numpy as np
from PIL import Image
import trimesh

from catalogue import ROOT,records,read_yaml
from oomp_labels import printed_codes,digest_for
from working_printed_pieces import links
from working_scad import digest, source, compile_mesh, individual
from working_fit import check
from working_archive import inventory


def metadata(node):
    return {m.get("key"):m.get("value") for m in node.findall("metadata") if m.get("key")}


def projects(folder,items,required):
    index = read_yaml(folder/"plates.yaml")
    assert index["template_sha256"]==digest(ROOT/index["template"])
    assert len(items)==index["total_plates"]
    assert len(index["files"])==math.ceil(len(items)/9)
    reports = {r["file"]:r for r in index.get("slice_validation",[])}
    count = 0
    for vol in index["files"]:
        path = folder/vol["file"]
        assert digest(path)==vol["sha256"]
        with ZipFile(path) as archive:
            model = archive.read("3D/3dmodel.model")
            settings = ET.fromstring(archive.read("Metadata/model_settings.config"))
            printer = json.loads(archive.read("Metadata/project_settings.config"))
        assert printer["filament_type"][0]=="PLA" and float(printer["layer_height"])==.2
        bodies = re.findall(rb"<mesh>(.*?)</mesh>",model,re.S)
        objects = {x.get("id"):metadata(x) for x in settings.findall("object")}
        build = ET.fromstring(model[model.index(b"<build>"):model.index(b"</build>")+8])
        length = len(vol["plates"])
        assert sum(r['printed_pieces'] for r in vol['plates'])==len(bodies)==len(objects)==len(build)
        if required or reports:
            report = reports[path.name]
            assert report["sha256"]==vol["sha256"] and len(report["plates"])==length
        cols = math.ceil(math.sqrt(length))
        for n,(row,plate) in enumerate(zip(vol["plates"],settings.findall("plate"),strict=True)):
            base,p = items[count]
            count += 1
            assert row["part_id"]==base.name and row["plate"]==n+1==int(metadata(plate)["plater_id"])
            assert metadata(plate)["plater_name"]==p["name_proper"]==row["name"]
            assert row["printed_pieces"]==len(p["oobb_details"]["printed_pieces"])
            bounds = []
            for j,(obj,spec) in enumerate(zip(plate.findall("model_instance"),p["oobb_details"]["printed_pieces"],strict=True)):
                k = sum(r["printed_pieces"] for r in vol["plates"][:n])+j
                oid = metadata(obj)["object_id"]
                assert oid==build[k].get("objectid") and objects[oid]["name"]==spec["name"]
                assert objects[oid]["extruder"]=="1" and build[k].get("printable")=="1"
                file = base/(spec["source"]+".stl")
                assert row["source_stls"][j]==file.relative_to(ROOT).as_posix()
                assert row["source_sha256"][j]==digest(file)
                mesh = trimesh.load_mesh(file)
                vertices = np.array(re.findall(rb'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"',bodies[k]),dtype=float)
                faces = np.array(re.findall(rb'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"',bodies[k]),dtype=int)
                assert np.allclose(vertices,mesh.vertices-mesh.bounds[0],rtol=0,atol=.00001),file
                assert np.array_equal(faces,mesh.faces)
                tr = list(map(float,build[k].get("transform").split()))
                assert tr[:9]==[1,0,0,0,1,0,0,0,1] and tr[11]==0
                low = np.array(tr[9:11])-256*1.2*np.array([n%cols,-(n//cols)])
                high = low+mesh.extents[:2]
                assert min(low)>=2.999 and max(high)<=253.001 and (low[0]>=18 or low[1]>=28)
                bounds.append((low,high))
            from itertools import combinations
            for (a,b),(c,d) in combinations(bounds,2):
                assert np.any(b<=c) or np.any(d<=a)
            if required or reports:
                result = report["plates"][n]
                assert result["plate"]==n+1 and result["objects"]==len(bounds) and result["filament_slots"]==[1]
                assert not result["warnings"] and result["gcode_bytes"]>0
    assert count==len(items)
    return len(index["files"])


def book(folder,p):
    out = folder/"assembly"
    data = json.loads((out/"assembly_manifest.json").read_bytes())
    report = json.loads((out/"validation.json").read_bytes())
    for file,sha in data["source_sha256"].items():
        assert digest(folder/file)==sha
    assert data["printed_piece_count"]==4
    assert data["intersections_mm3"] == check(folder,p["oobb_details"])
    assert data["physical_item_count"] == 7
    steps = p["oobb_details"]["steps"]
    assert [s["action"] for s in steps]==[s["action"] for s in data["steps"]]
    assert sorted(key for step in steps for key in step["add"])==sorted(data["parts"])
    with (out/"parts.csv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows)==len(data["parts"])
    for r in rows:
        item = data["parts"][r["key"]]
        assert int(r["quantity"])==item["quantity"] and int(r["step"])==item["step"]
        assert r["identity"]==item["id"] and r["short_url"]==item.get("short_url","")
    pdf = out/"assembly_instructions.pdf"
    html = out/"assembly_instructions.html"
    assert digest(pdf)==report["pdf_sha256"] and digest(html)==report["html_sha256"]
    viewer = json.loads(html.read_text(encoding="utf-8").split('<script id="viewer-data" type="application/json">')[1].split('</script>')[0])
    assert [x["steps"] for x in viewer["slides"] if x["kind"]=="instructions"]==[list(range(1,len(steps)+1))]
    assert len(viewer["slides"])==len(viewer["images"])==8
    assert {x["name"]:base64.b64decode(x["base64"]) for x in viewer["downloads"]}=={pdf.name:pdf.read_bytes(),"parts.csv":(out/"parts.csv").read_bytes()}
    with fitz.open(pdf) as document:
        assert len(document)==8
        assert folder.name in "".join(document[0].get_text().split()),folder.name
        for i,page in enumerate(document,1):
            assert abs(page.rect.width-842)<1 and abs(page.rect.height-595)<1
            with Image.open(out/f"pages/page_{i:02d}.png") as im:
                im.verify()
        for i in (2,3):
            assert {link["uri"] for link in document[i].get_links()}=={item["identity_source"] for item in data["parts"].values() if "short_url" in item}
    for i in range(1,len(steps)+2):
        assert (out/f"cards/step_{i:02d}.png").is_file()
def validate_part(folder,part,scad):
    d = part["oobb_details"]
    assert read_yaml(ROOT/"parts_source"/folder.name/"working.yaml")["oobb_details"]==d
    assert digest(ROOT/"navigation_oobb/current"/d["kind"]/folder.name/"3dpr.stl")==digest(folder/"3dpr.stl")
    assert part["md5"]==digest_for(part["id"])
    assert part["md5_6_alpha"]==printed_codes(part)[0]
    mesh = trimesh.load_mesh(folder/"3dpr.stl")
    assert mesh.is_volume and mesh.body_count==len(d["printed_pieces"])
    assert all(abs(m.bounds[0,2])<.0001 for m in mesh.split())
    cad = (folder/"3dpr.scad").read_text()
    if scad:
        fresh = compile_mesh(cad)
        assert np.allclose(fresh.bounds,mesh.bounds) and abs(fresh.volume-mesh.volume)<.001
        assert fresh.euler_number==mesh.euler_number
    if d["kind"] != "kit":
        assert np.allclose(mesh.extents[[0,2]],[d["diameter"],d["depth"]],atol=.0001)
        assert cad==source(d)
        original = ROOT/"scad_output"/d["archive"]
        assert (original/"3dpr.stl").is_file()
        assert (original/"3dpr.scad").is_file()
        if d.get("fastener_type")=="nut":
            assert cad.count("cube(")==2 and "rotate([180, 0, 0])" in cad
            assert d["seat_depth"]+.4<d["body_depth"]
            assert "mirror([0, 0, 1])" in cad
        if d.get("sleeve_depth"):
            assert np.isclose(mesh.section([0,0,1],[0,0,d["body_depth"]+.3]).extents[0],5.75)
    else:
        book(folder,part)
    rows = json.loads((folder/"pieces.json").read_bytes())
    for spec,row in zip(d["printed_pieces"],rows,strict=True):
        leaf = folder/row["folder"]
        assert row["links"]==links(part,spec["index"]) and row["step"]==spec["step"]
        assert row==read_yaml(leaf/"piece.yaml") and row["role"]==spec["role"]
        for ext in ("png","scad","stl"):
            assert row[ext+"_sha256"]==digest(leaf/("3dpr."+ext))
        expected = individual(spec) if "design" in spec else cad
        assert (leaf/"3dpr.scad").read_text()==expected
        if "design" not in spec:
            assert digest(leaf/"3dpr.stl")==digest(folder/"3dpr.stl")
        else:
            single = trimesh.load_mesh(leaf/"3dpr.stl")
            x,y = ((-10,10),(10,10),(-10,-10),(10,-10))[spec["index"]-1]
            placed, = [m for m in mesh.split() if np.linalg.norm(m.bounds.mean(axis=0)[:2]-[x,y]) < .01]
            assert np.allclose(placed.bounds,single.bounds+[x,y,0],atol=.001)
            assert abs(single.volume-placed.volume)<.001 and single.euler_number==placed.euler_number
    for img in ("3dpr.png","3dpr_300.png","3dpr_presentation.png"):
        with Image.open(folder/img) as art:
            art.verify()


def validate_archive(items):
    rows = inventory()
    with (ROOT/"output/archive/sizes.csv").open(encoding="utf-8") as f:
        for row,record in zip(rows,csv.DictReader(f),strict=True):
            assert all(record[k]==v for k,v in row.items())
            assert bool(record["stl"])==(row["status"]=="Archived")
            for k in ("stl","cad"):
                if record[k]:
                    assert (ROOT/"output/archive"/record[k]).is_file()
    finder = (ROOT/"output/archive/finder.html").read_text(encoding="utf-8")
    assert json.loads(finder.split('<script id="records" type="application/json">')[1].split('</script>')[0])==rows
    assert len(rows)==5032 and sum(r["status"]=="No solid" for r in rows)==8
    families = json.loads((ROOT/"config/cosmetic.json").read_bytes())["families"]
    new = {p["oobb_details"]["legacy"] for f,p in items if p["oobb_details"]["kind"]=="adapter"}
    old = {r["code"] for r in rows}-{"cap"}
    assert old-new=={"m3","m3d5_screw_wood","m3_nut","m5_screw_wood","m6_nut"}
    assert len(new)==7 and len(families)==7 and len(items)==14
    paths = [ROOT/"readme.md",ROOT/"README_AI.md",ROOT/"output/main/README.md"]
    paths.extend((ROOT/"parts").rglob("*.md"))
    paths.extend((ROOT/"navigation_oobb/current").rglob("*.md"))
    count = 0
    for path in paths:
        for url in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding="utf-8")):
            if "://" in url or url.startswith("#"):
                continue
            dest = path.parent/url.split("#")[0]
            assert dest.exists(),(path,url)
            count+=1
    print(f"Verified {len(rows)} historical records and {count} documentation links.")


def main(**kwargs):
    if not __debug__:
        raise RuntimeError("Run without -O so validation assertions are enabled")
    kwargs.setdefault("filter","")
    kwargs.setdefault("slice_profiles",False)
    items = records(ROOT,kwargs["filter"])
    for folder,p in items:
        validate_part(folder,p,kwargs.get("scad",False))
        projects(folder,[(folder,p)],kwargs["slice_profiles"])
    if not kwargs["filter"]:
        projects(ROOT/"output/main",items,kwargs["slice_profiles"])
        validate_archive(items)
    print(f"Checked {len(items)} designs, editable plates and indexed pieces.")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--slice",action="store_true",dest="slice_profiles")
    parser.add_argument("--scad",action="store_true")
    parser.add_argument("--filter",default="")
    main(**vars(parser.parse_args()))
