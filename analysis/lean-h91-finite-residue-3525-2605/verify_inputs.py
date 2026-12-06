#!/usr/bin/env python3
"""Offline provenance validation. Upstream programs are parsed, never executed."""
import ast
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
PINS = {
    "3525-frozen_specification.json": "81e83610dfa52a8994359598a197a232aea0ee46fcefe530cb652830dfd43a9c",
    "3525-replay_mod23.py": "d916ce45466bfda529d942912e4e765f2f1181706817f77d973d34fdabb9d7f2",
    "3208-original.py": "d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c",
    "2605-offset_check.py": "ffe4e6861ddbd889e595d26163268b7925ab08a323a7463049892d2d86c2a349",
}


def require(test, message):
    if not test:
        raise ValueError(message)


def literal(tree, key):
    (value,) = (ast.literal_eval(node.value) for node in tree.body
                if isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id == key)
    return value


data = {}
for name, pin in PINS.items():
    raw = (ROOT / "source" / name).read_bytes()
    require(sha256(raw).hexdigest() == pin, f"wrong upstream bytes: {name}")
    data[name] = raw

spec = json.loads(data["3525-frozen_specification.json"])
original = ast.parse(data["3208-original.py"])
replay = ast.parse(data["3525-replay_mod23.py"])
transfer = ast.parse(data["2605-offset_check.py"])
lean = (ROOT / "Native3525.lean").read_text(encoding="utf-8")

require(spec["baseline"] == "21ca85cc4eb2058ea165ceedabeb60425532a54d" and
        spec["input_head"] == "4cc514239eb6b380e43dfa6002b7a944dd4e380d",
        "wrong frozen revision")
for raw_key, lean_name in (("E","frozenE"),("S","frozenS")):
    match = re.search(r"^def " + lean_name + r" : Nat := (\d+)$", lean, re.M)
    require(match is not None and int(match[1]) == int(spec[raw_key]) ==
            literal(original,raw_key), f"{raw_key} was transcribed incorrectly")
gamma = tuple(spec["gamma_Qsqrt250"])
require(gamma == literal(original,"GAMMA") and
        f"def gamma : Pair := ({gamma[0]},{gamma[1]})" in lean, "wrong gamma")
for key, lean_text in (("f","def f : Poly :="),("M","eval 2")):
    vector = json.dumps(literal(replay,key),separators=(",",":"))
    require(f"{lean_text} {vector}" in lean, f"wrong {key} for #3525")
require(any(isinstance(n,ast.Assert) and
            ast.unparse(n.test) == "a % 11 == 0 and f % 11 == 6 and (v % 121 == 55)"
            for n in transfer.body), "wrong #2605 transfer source")
print("PIN PASS #3525 frozen E/S/gamma and polynomial coefficients, #2605 marked mod-11 source")
