"""Declare each printable design and the parts required for the joint."""
from pathlib import Path
import re
import yaml

ROOT = Path(__file__).resolve().parent
URL = "https://github.com/oomlout/oomlout_oobb_hardware_screw_nut_adapter"


def identity(d):
    return "_".join(d["taxonomy"])


def title(d):
    return d["title"]


def definitions(**kwargs):
    kwargs.setdefault("root", ROOT)
    kwargs.setdefault("filter", "")
    parts = []
    source = Path(kwargs["root"])/"config/part_details"
    for path in sorted(source.glob("*/working.yaml")):
        if kwargs["filter"] not in path.parent.name:
            continue
        d = yaml.safe_load(path.read_bytes())
        key = identity(d)
        if key != path.parent.name or not re.fullmatch("[a-z0-9_]+", key):
            raise ValueError(path)
        if d["kind"] == "adapter":
            if abs(d["depth"] - d["sleeve_depth"] - d["body_depth"]) > .0001:
                raise ValueError("Check body and sleeve heights")
            if d["sleeve_depth"] and d["sleeve_diameter"]/2 - d["bore_radius"] < .45:
                raise ValueError("Sleeve wall too thin")
            if d["fastener_type"] == "nut" and (not d["overhang"] or d["bridge_layer"] != .2):
                raise ValueError("Nut seats require both 0.2 mm bridges")
        kit = d["kind"] == "kit"
        if len(d["printed_pieces"]) != (4 if kit else 1):
            raise ValueError(key)
        for i, piece in enumerate(d["printed_pieces"],1):
            if (piece["index"],piece["source"],piece["quantity"],piece["slot"],piece["plate"]) != (
                    i, f"part_{i}/3dpr" if kit else "3dpr", 1, 1, 1):
                raise ValueError(piece)
            if kit and (piece["role"] not in d["steps"][piece["step"]-1]["add"]
                        or not (source/piece["design"]/"working.yaml").is_file()):
                raise ValueError(piece)
        d.update(oobb_type=d["kind"], run_scad=True, run_solidcraft=False)
        option = dict(name=d["kind"], oobb_details=d)
        for i, token in enumerate(d["taxonomy"],1):
            option[f"taxonomy_{i}"] = token
        parts.append(option)
    if not parts:
        raise ValueError("No matching part definitions")
    return parts


def main(**kwargs):
    return definitions(**kwargs)
