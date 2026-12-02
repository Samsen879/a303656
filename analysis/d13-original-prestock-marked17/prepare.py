#!/usr/bin/env python3
"""Check pinned source predicates without running any archived verifier."""
from ast import FunctionDef, get_source_segment, parse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

PINS = json.loads(Path(__file__).with_name("SOURCE-PINS.json").read_text())
MIXED = ("D13_fixed_U_mixed_p2p3_low_complete.zip", "D13_fixed_U_interpolated_phases.zip",
         "D13_fixed_U_mixed_and_phase49.zip")
WEIGHTED = ("D13_fixed_U_residual_classes.zip", "D13_fixed_U_inverse_square_axis.zip",
            "D13_fixed_U_signed_height_phase.zip", "D13_fixed_U_weighted_complement.zip")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def pinned(data, digest, name):
    require(sha256(data).hexdigest() == digest, f"SHA-256 mismatch: {name}")
    return data


def nested(data, names):
    for name in names:
        with ZipFile(BytesIO(data)) as archive:
            require(archive.namelist().count(name) == 1, f"missing or duplicate: {name}")
            data = archive.read(name)
    return data


def function(text, name):
    node, = (node for node in parse(text).body if isinstance(node, FunctionDef) and node.name == name)
    return get_source_segment(text,node)


def numbered_lines(text, *pieces):
    for piece in pieces:
        index = text.index(piece)
        print(f"  line {text.count(chr(10),0,index)+1}: {piece}", flush=True)


def audit_scope(root, control):
    files = {key: pinned((root/path).read_bytes(),digest,key).decode()
             for key,(path,digest) in PINS["source_audit"].items()}
    base = files["j12_verifier"]
    exact = function(base,"exact")
    gate17 = function(base,"gate17")
    wrapper = function(files["j10_wrapper"],"native_setup")
    inherited = PINS["source_audit"]["j12_verifier"][1]
    require(inherited in files["j10_wrapper"] and 'body.replace("PHASE=12' in wrapper and
            ',"PHASE=10' in wrapper and 'g["PHASE"]==10' in wrapper,
            "phase-10 source inheritance changed")
    require('e=F*s*u' in exact and 'gcd(e,R)==F*u' in exact and 'k%f[25]==0' in exact and
            'return e,isq(L2),isq(M2)' in exact and
            exact.index('gcd(e,R)==F*u') < exact.index('return e,isq(L2),isq(M2)'),
            "original stock predicate / exact square ordering changed")
    require('h=vp(E,17)' in gate17 and 'and u%17' in gate17 and 'M0//289' in gate17,
            "original marked gate changed")
    require(control.decode() in function(base,"nonunit_control"),
            "literal saved near miss changed in original verifier")
    require('u|Rprime' in files["intervals_proof"] and
            'u|R1 and the remaining square gates' in files["cross_phase_proof"] and
            'h=vp(E,17)' in function(files["intervals_verifier"],"gate17"),
            "ancestor conditions changed")
    print("Pinned phase-10 inheritance, exact stock/square predicates and local gate source checked")
    numbered_lines(base,"gcd(e,R)==F*u","return e,isq(L2),isq(M2)","h=vp(E,17)","F*B**3>EU")


def main(caps_path, stock_path, stage, source_root=None):
    a = PINS["archives"]
    m = PINS["archived_members"]
    caps = pinned(caps_path.read_bytes(),a["order_caps"],caps_path.name)
    stock = pinned(stock_path.read_bytes(),a["stock_split"],stock_path.name)
    gauss = pinned(nested(stock,("D13-original-signed-gaussian-witness.zip",)),a["gaussian"],"gaussian")
    anchor = pinned(nested(gauss,("AnchorData.lean",)),m["AnchorData.lean"],"anchor literals")
    stock_module = pinned(nested(stock,("StockData.lean",)),m["StockData.lean"],"stock literals")
    mixed = nested(caps,MIXED)
    verifier = pinned(nested(mixed,("verify_mixed_and_phase49.py",)),m["mixed_verifier"],"mixed verifier")
    mixed_proof = pinned(nested(mixed,("PROOF.md",)),m["mixed_proof"],"mixed proof")
    weighted = pinned(nested(mixed,WEIGHTED+("PROOF.md",)),m["weighted_proof"],"weighted proof")
    caps_proof = pinned(nested(caps,("PROOF.md",)),m["caps_proof"],"caps proof")
    require(b"where blocks 34 and 36 are absent from k" in mixed_proof and
            b"Consequently f[25] is wholly in k" in weighted and b"e=F s u, s|P, u|R'" in caps_proof,
            "archived source scope changed")
    old_control = re.search(rb"^control_e=(\d+)$",verifier,re.M)
    new_control = re.search(rb"^def controlE : Nat := (\d+)$",stock_module,re.M)
    require(old_control and new_control and old_control[1] == new_control[1],
            "saved mixed control identity changed")
    (stage/"AnchorData.lean").write_bytes(anchor)
    (stage/"StockData.lean").write_bytes(stock_module)
    print("Pinned archived scope, native literals and saved mixed-divisor identity checked")
    if source_root is not None:
        audit_scope(source_root,old_control[1])


if __name__ == "__main__":
    if len(sys.argv) not in (4,5):
        raise SystemExit("usage: python3 prepare.py ORDER_CAPS.zip STOCK_SPLIT.zip STAGE [SOURCE_ROOT]")
    main(*map(Path,sys.argv[1:]))
