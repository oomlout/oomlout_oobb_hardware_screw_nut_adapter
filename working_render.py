"""Render only changed assembly views in the shared OOBB Blender studio."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import copy
import hashlib
import json
import os
import shutil
import subprocess
from tempfile import TemporaryDirectory
from PIL import Image

from catalogue import ROOT,records
from working_fit import fitted

TOOLS = ROOT/"components/instructions"
CACHE = ROOT/"build/studio"


def stage_for(folder):
    return CACHE/hashlib.sha256(folder.name.encode()).hexdigest()[:16]


def scene(folder,d):
    raw = stage_for(folder)/"raw"
    raw.mkdir(parents=True,exist_ok=True)
    jobs = []
    eye = (1.15,-1.55,1.45)
    below = (1.15,-1.55,-1.4)

    def job(name,objects,direction=eye,size=740):
        jobs.append(dict(target=str(raw/(name+".png")),objects=objects,eye=list(direction),size=size))

    file = str(folder/"3dpr.stl")
    job("bed",[[file,"teal",[0,0,0],[0,0,0]]])
    if d["kind"] != "kit":
        angle = 180 if d.get("sleeve_depth") or d.get("fastener_type")=="nut" or d["kind"]=="cap" else 0
        job("face",[[file,"teal",[0,0,0],[angle,0,0]]],(1.2,-1.4,1.85))
        return jobs
    objects = fitted(folder,d)

    def arrange(keys, moves):
        result = []
        for key in keys:
            item = copy.deepcopy(objects[key])
            item[2][2] += moves.get(key,0)
            result.append(item)
        return result

    for key,item in objects.items():
        single = copy.deepcopy(item)
        if key=="screw":
            single[3][0] = 55
        job("part_"+key,[single],below if key in ("holder","upper") else eye,480)
    present = []
    for i, step in enumerate(d["steps"],1):
        present.extend(step["add"])
        moves = ({"seat":6},{"holder":-5,"nut":-10},{"screw":13},{"upper":8,"lower":-8})[i-1]
        direction = below if i==2 else ((1,-1.55,.65) if i==4 else eye)
        job(f"step_{i:02d}",arrange(present,moves),direction,920)
    job("book_cover",arrange(present,{}),(1.25,-1.7,.91),1000)
    job("underside",arrange(present[:-2],{}),below)
    job("exploded",arrange(present,dict(seat=6,screw=20,upper=25,holder=-6,nut=-11,lower=-17)),(1,-1.65,.82))
    return jobs


def main(**kwargs):
    jobs = []
    for folder,p in records(ROOT,kwargs.get("filter","")):
        jobs.extend(scene(folder,p["oobb_details"]))
    exe = os.getenv("BLENDER_EXE") or shutil.which("blender")
    if not exe:
        raise FileNotFoundError("Set BLENDER_EXE or add Blender to PATH")
    cachefile = CACHE / "render_hashes.json"
    previous = json.loads(cachefile.read_bytes()) if cachefile.exists() else {}
    worker = hashlib.sha256((TOOLS / "render.py").read_bytes()).hexdigest()

    def sig(job):
        return hashlib.sha256(
            (
                worker
                + json.dumps(job, sort_keys=True)
                + "".join(
                    hashlib.sha256(Path(i[0]).read_bytes()).hexdigest()
                    for i in job["objects"]
                )
            ).encode()
        ).hexdigest()

    hashes = {job["target"]: sig(job) for job in jobs}

    def current(target):
        return dict(
            source=hashes[target],
            image=hashlib.sha256(Path(target).read_bytes()).hexdigest(),
        )

    pending = [
        job
        for job in jobs
        if not Path(job["target"]).is_file()
        or previous.get(job["target"]) != current(job["target"])
    ]
    print(f"Rendering {len(pending)} of {len(jobs)} views", flush=True)

    def run(batch):
        selected = pending[batch::2]
        if not selected:
            return
        # Blender and its STL importer have narrower path limits than Python.
        # Render a short, self-contained batch and publish only complete files.
        with TemporaryDirectory(prefix="adapter-") as temp:
            scratch = Path(temp)
            staged = copy.deepcopy(selected)
            inputs = {}
            for i, job in enumerate(staged):
                job["target"] = str(scratch / f"view_{i}.png")
                for item in job["objects"]:
                    name = item[0]
                    if name not in inputs:
                        source = scratch / f"mesh_{len(inputs)}.stl"
                        shutil.copyfile(name, source)
                        inputs[name] = str(source)
                    item[0] = inputs[name]
            file = scratch / "jobs.json"
            file.write_text(json.dumps(staged), encoding="utf-8")
            with (CACHE / f"blender_{batch}.log").open("w") as log:
                subprocess.run(
                    [exe, "--background", "--factory-startup", "--python-exit-code", "1",
                     "--python", str(TOOLS / "render.py"), "--", str(file)],
                    stdout=log, stderr=subprocess.STDOUT, check=True,
                )
            for job, destination in zip(staged, selected, strict=True):
                with Image.open(job["target"]) as rendered:
                    if not rendered.getchannel("A").getbbox():
                        raise ValueError(f"Blank assembly view {destination['target']}")
                shutil.copyfile(job["target"], destination["target"])

    with ThreadPoolExecutor(max_workers=min(2,kwargs.get("workers",2))) as pool:
        list(pool.map(run, range(2)))
    previous.update({p: current(p) for p in hashes})
    cachefile.write_text(json.dumps(previous, indent=2), encoding="utf-8")

if __name__=="__main__":
    main()
