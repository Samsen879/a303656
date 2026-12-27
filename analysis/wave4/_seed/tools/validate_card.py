#!/usr/bin/env python3
"""Validate a wave-4 card.json without third-party packages.

Usage: python3 -I tools/validate_card.py CARD.json [targets.json]
Checks the required fields, enums and types of schema/result_card.schema.json,
the claim-id format, that the target is registered (unless the card is marked
DRIFT), and the extra fields a REFEREE card needs. Exit code 0 = valid.
"""
import json
import os
import re
import sys

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_candidates = [os.path.join(here, "schema", "result_card.schema.json"),
               os.path.join(here, "_seed", "schema", "result_card.schema.json")]
schema = json.load(open(next(p for p in _candidates if os.path.exists(p)), encoding="utf-8"))
errors = []


def err(msg):
    errors.append(msg)


def check(obj, sch, path):
    if "const" in sch and obj != sch["const"]:
        err(f"{path}: expected {sch['const']!r}")
    if "enum" in sch and obj not in sch["enum"]:
        err(f"{path}: {obj!r} not in {sch['enum']}")
    t = sch.get("type")
    types = {"object": dict, "array": list, "string": str, "integer": int}
    if t and not isinstance(obj, types[t]) or (t == "integer" and isinstance(obj, bool)):
        err(f"{path}: expected {t}")
        return
    if t == "string":
        if len(obj) < sch.get("minLength", 0):
            err(f"{path}: too short")
        if "maxLength" in sch and len(obj) > sch["maxLength"]:
            err(f"{path}: too long")
        if "pattern" in sch and not re.match(sch["pattern"], obj):
            err(f"{path}: does not match {sch['pattern']}")
    if t == "integer":
        if "minimum" in sch and obj < sch["minimum"]:
            err(f"{path}: below minimum")
        if "maximum" in sch and obj > sch["maximum"]:
            err(f"{path}: above maximum")
    if t == "object":
        props = sch.get("properties", {})
        for k in sch.get("required", []):
            if k not in obj:
                err(f"{path}.{k}: missing")
        if sch.get("additionalProperties") is False:
            for k in obj:
                if k not in props:
                    err(f"{path}.{k}: unexpected field")
        for k, v in obj.items():
            if k in props:
                check(v, props[k], f"{path}.{k}")
    if t == "array":
        for i, v in enumerate(obj):
            check(v, sch.get("items", {}), f"{path}[{i}]")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    card = json.load(open(sys.argv[1], encoding="utf-8"))
    check(card, schema, "card")
    tpath = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "targets.json")
    targets = {t["id"] for t in json.load(open(tpath, encoding="utf-8"))["targets"]}
    if card.get("ledger", {}).get("status") != "DRIFT" and card.get("target_id") not in targets:
        err(f"card.target_id: {card.get('target_id')!r} is not registered (mark ledger.status DRIFT or fix)")
    if card.get("claim_type") == "REFEREE":
        for k in ("reviewed_claim_id", "verdict"):
            if k not in card:
                err(f"card.{k}: required for REFEREE cards")
    if card.get("claim_type") in ("PROVED", "CONDITIONAL", "NEGATIVE_STRUCTURAL") and \
            card.get("referee", {}).get("status") == "NOT_REQUIRED":
        err("card.referee.status: proof claims always need a referee")
    if errors:
        print("INVALID")
        for e in errors:
            print("  " + e)
        return 1
    print("VALID")
    return 0


if __name__ == "__main__":
    sys.exit(main())
