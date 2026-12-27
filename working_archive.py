"""Index archived variants without regenerating or renaming historical outputs."""
from collections import Counter
import csv
import json
import re
from catalogue import ROOT
from working_populate import URL
from working_oomp import write_text

PREFIX = "oobb_part_oomlout_oobb_hardware_screw_nut_adapter_"
ADAPTER = re.compile(r"adapter_1_width_1_height_(\d+)_diameter_([\d_]+)_mm_depth_(.*)_\1_mm_diameter_to_(flat|m6_bolt)(_capped_finish)?_extra")
CAP = re.compile(r"cap_1_width_1_height_(?:(\d+)_diameter_)?3_mm_depth_(over|small|large)_size(?:_\d+_diameter)?(?:_(\w+)_decoration)?_extra")


def label(code):
    size, _, style = code.partition("_")
    return size.upper().replace("D",".")+" "+{"":"countersunk","nut":"nut","screw_wood":"wood screw"}[style]


def parse(name):
    stem = name.removeprefix(PREFIX)
    match = ADAPTER.fullmatch(stem)
    if match:
        diameter, depth, code, mount, finish = match.groups()
        return dict(family=label(code),diameter=diameter,depth=depth.replace("_","."),
                    style="insert recess" if finish else "plain",mount=mount.replace("_bolt","").upper(),
                    marking="",code=code)
    match = CAP.fullmatch(stem)
    if not match:
        raise ValueError(name)
    diameter, kind, marking = match.groups()
    return dict(family="Cap",diameter=diameter or ("10" if kind=="small" else "12.5"),depth="3",
                style="over-cap" if diameter else kind+" insert",mount="",marking=marking or "blank",code="cap")


def inventory():
    rows = []
    for folder in sorted((ROOT/"scad_output").iterdir()):
        if not folder.is_dir():
            continue
        row = parse(folder.name)
        names = {p.name for p in folder.iterdir()}
        if not {"3dpr.scad","3dpr.png","working.yaml"} <= names:
            raise ValueError(folder)
        status = "Archived"
        if "3dpr.stl" not in names:
            if not (row["code"]=="m6_nut" and row["diameter"] in ("8","10") and row["depth"]=="3"):
                raise ValueError(f"Missing STL at {folder}")
            status = "No solid"
        rows.append(dict(row, status=status, folder=folder.name))
    return rows


def main(**kwargs):
    rows = inventory()
    out = ROOT/"output/archive"
    out.mkdir(parents=True,exist_ok=True)
    with (out/"sizes.csv").open("w",encoding="utf-8",newline="") as stream:
        writer = csv.DictWriter(stream,fieldnames=[*rows[0],"cad","stl"],lineterminator="\n")
        writer.writeheader()
        for row in rows:
            path = "../../scad_output/"+row["folder"]+"/3dpr."
            writer.writerow(dict(row,cad=path+"scad",stl=path+"stl" if row["status"]=="Archived" else ""))
    template = (ROOT/"source_file/finder.html").read_text(encoding="utf-8")
    write_text(out/"finder.html",template.replace("__ROOT__",URL).replace("__DATA__",json.dumps(rows,separators=(",",":"))))
    print("Archive",len(rows),Counter(row["status"] for row in rows))
    return rows


if __name__ == "__main__":
    main()
