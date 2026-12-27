"""Publish the size selector, adapter notes and the joint instructions."""
from collections import Counter, defaultdict
import json
import shutil

from catalogue import ROOT, records
from working_archive import label
from working_populate import URL
from working_oomp import write_text

NOTICE = "AI-generated CAD illustrations. Physical fit, cap retention and load capacity have not been tested."


def part(folder,p):
    d = p["oobb_details"]
    kind = d["kind"]
    text = f"""# {d['title']}

[All sizes](../../readme.md) · [Editable P1S project](working.3mf) · [STL](3dpr.stl) · [OpenSCAD](3dpr.scad) · [Plate settings](plates.yaml)

[![{d['title']}](3dpr_presentation.png)](3dpr.png)

## Print

{d['note']} The P1S project uses black PLA on a 0.4 mm nozzle at 0.2 mm layers. Inspect the slice before printing.

## Parts

"""
    for item in d["printed_pieces"]:
        index = item["index"]
        text += f"- [{item['name']}](part_{index}/README.md) · [Print one](part_{index}/3dpr.stl)"
        if "design" in item:
            text += f" · [Individual project](../{item['design']}/working.3mf)"
        text += "\n"
    if kind == "adapter":
        seat = "hex pocket, %.2f mm across flats"%(3**.5*d["seat_radius"]) if d["fastener_type"]=="nut" else f"conical seat, {2*d['seat_radius']:g} mm at the opening"
        placement = (f"Push the {d['sleeve_depth']:g} mm long, 5.75 mm diameter sleeve into the M6 clearance hole."
                     if d["sleeve_depth"] else "Centre the flat side on the mounting hole.")
        text += f"""
## Fit

The flange is 12 mm across and {d['body_depth']:g} mm thick. It has a {2*d['bore_radius']:g} mm through-hole and a {seat}. The pocket is {d['seat_depth']:g} mm deep.

1. {placement} Keep the pocket facing out.
2. Seat the {d['fastener']}. Check the dimensions against the actual fastener. Allow for the flange when choosing the screw length.
3. Check that neither the head, nut nor thread stands above the rim. Press a [smooth 14 mm cap](../{d['matching_cap']}/README.md) over the flange. Test the taper by hand first.
"""
    if kind == "cap":
        text += """
## Fit

The 1 mm roof covers the fastener. The 3 mm skirt fits over a 12 mm flange with a nominal 0.075 mm radial squeeze near the roof. Print a sample before committing to a batch. The archive's small and large inserts fit inside a recess and use different geometry.
"""
    if kind == "kit":
        for item in d["hardware"].values():
            text += f"- Supply one [{item['name']}]({item['identity_source']})\n"
        text += f"""
## Assembly

[PDF](assembly/assembly_instructions.pdf) · [Save the offline viewer]({URL}/raw/main/parts/{folder.name}/assembly/assembly_instructions.html) · [Inventory](assembly/parts.csv)

The two caps are identical. The example uses a 12 mm countersunk screw measured including its head. Only the screw seat has a sleeve. The guide shows teal prints on a black plate to make the joint easier to see.
"""
        for i,step in enumerate(d["steps"],1):
            text += f"\n### {i}. {step['title']}\n\n{step['action']}\n\n[<img src=\"assembly/cards/step_{i:02d}.png\" width=\"480\" alt=\"{step['title']}\">](assembly/cards/step_{i:02d}.png)\n"
        text += """
The model places the screw head 0.2 mm below its rim and the tip 0.4 mm inside the opposite rim. The nominal thread overlap is 1.8 mm. Display models omit thread engagement. Check your actual plate thickness, screw length and seated nut before adding caps.
"""
    if "archive" in d:
        text += f"\n[Original drawing](../../scad_output/{d['archive']}/3dpr.scad) · [Changes from the archive](../../README_AI.md)\n"
    text += f"\n{NOTICE}\n\n[Build information](README_AI.md) · [Indexed files](pieces.json) · [Label](label_oomp.svg)\n"
    write_text(folder/"README.md",text)
    write_text(folder/"README_AI.md",f"""# Rebuild {d['title']}

Edit the [part definition](../../config/part_details/{folder.name}/working.yaml) and run `python action_make_all.py --slice` in the [project root](../../README_AI.md). Review both the mesh and the plate preview after dimensional changes.

[Populated source](../../parts_source/{folder.name}/working.yaml) · [Materialised record](working.yaml) · [Piece records](pieces.json)
""")
    nav = ROOT/"navigation_oobb/current"/kind/folder.name
    nav.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(folder/"3dpr.stl", nav/"3dpr.stl")
    write_text(nav/"README.md",f"# {d['title']}\n\n[Design](../../../../parts/{folder.name}/README.md) · [STL](3dpr.stl)\n")


def overview(items, archive):
    groups = defaultdict(dict)
    nav = "# Active screw and nut adapters\n\n"
    for folder,p in items:
        d = p["oobb_details"]
        nav += f"- [{d['title']}]({d['kind']}/{folder.name}/README.md)\n"
        if d["kind"] == "kit":
            kit = folder.relative_to(ROOT).as_posix()
        elif d["kind"] == "cap":
            cap = folder.relative_to(ROOT).as_posix()
        else:
            groups[d["legacy"]][d["mount"]] = folder.name
    write_text(ROOT/"navigation_oobb/current/README.md",nav)
    other = json.loads((ROOT/"config/cosmetic.json").read_bytes())
    repo = "https://github.com/oomlout/"+other["repo"]
    text = f"""# OOBB screw and nut adapters

Choose a printed seat for a countersunk screw, a wood screw or a hex nut. All 12 adapters in this range take the same [14 mm smooth over-cap]({cap}/README.md). A flat seat rests against the work. A sleeved seat centres a smaller fastener inside an M6 clearance hole.

[<img src="{kit}/3dpr_presentation.png" width="860" alt="Completed M2.5 joint and order of the two adapters and caps">]({kit}/README.md)

## Make a two-sided joint

Print the [four-piece M2.5 project]({kit}/working.3mf) or its [combined STL]({kit}/3dpr.stl). Supply a 6 mm thick 3 × 3 plate, an M2.5 × 12 mm countersunk screw and an M2.5 nut.

[Four illustrated steps]({kit}/README.md#assembly) · [PDF]({kit}/assembly/assembly_instructions.pdf) · [Download offline viewer]({URL}/raw/main/{kit}/assembly/assembly_instructions.html) · [Parts CSV]({kit}/assembly/parts.csv)

## Choose a single adapter

[All P1S plates](output/main/README.md) · [Cap STL]({cap}/3dpr.stl) · [Browse individual files](navigation_oobb/current/README.md)

Fastener | Flat base | M6 clearance hole
---|---|---
"""
    for code,pair in sorted(groups.items()):
        def cell(key):
            if key not in pair:
                return "Use flat and centre by hand"
            rel = "parts/"+pair[key]
            return f"[Details]({rel}/README.md) · [STL]({rel}/3dpr.stl) · [3MF]({rel}/working.3mf)"
        text += f"{label(code)} | {cell('to_flat')} | {cell('to_m6')}\n"
    text += f"""
The 4 mm wood screw and M5 nut bores leave too little wall for the sleeve. For all sizes, check head width, nut height and screw projection before pressing the cap on. The taper tightens towards the roof. Print one first.

## Compare the original range

[Download the searchable archive]({URL}/raw/main/output/archive/finder.html) and open it in a browser, or [download the CSV](output/archive/sizes.csv). The finder works offline. Its file links open GitHub. The archive retains the original print orientations and dimensions.

Fastener | Archived drawings | Available STLs | Current range
---|---:|---:|---
"""
    counts = Counter(row["code"] for row in archive)
    stls = Counter(row["code"] for row in archive if row["status"]=="Archived")
    for code in sorted(counts.keys()-{"cap"}):
        key = code.replace("m3d5","m3_5") if code!="m3" else "m3_countersunk"
        if code in groups:
            target = f"[12 mm flange](parts/{groups[code]['to_flat']}/README.md)"
        else:
            ref = other["families"][key]
            target = " · ".join(f"[Cosmetic {k.replace('to_','')}]({repo}/tree/main/parts/{v})" for k,v in ref.items())
        text += f"{label(code)} | {counts[code]} | {stls[code]} | {target}\n"
    text += f"""Caps | {counts['cap']} | {stls['cap']} | [Smooth over-cap]({cap}/README.md)

The [cosmetic range]({repo}) also includes M5 self-tapping countersunk and 6 mm wood screw adapters. Match caps within each range. The archive includes push-in plugs, over-caps, markings and spacers up to 30 mm deep.

**Eight original M6 nut drawings have no solid to print.** The 5 mm hex cut is wider and deeper than the shallow 8 and 10 mm bodies. The index flags them and omits their STL links. Other archived files are listed by availability, without a fit guarantee.

[Build and comparison notes](README_AI.md) · [Original project files](output/) · [OOBB](https://github.com/oomlout/oomlout_oobb_version_5)

{NOTICE}
"""
    write_text(ROOT/"readme.md",text)


def main(**kwargs):
    items = records(ROOT,kwargs.get("filter",""))
    for folder,p in items:
        part(folder,p)
    if not kwargs.get("filter"):
        import working_archive
        overview(items,working_archive.main())


if __name__=="__main__":
    main()
