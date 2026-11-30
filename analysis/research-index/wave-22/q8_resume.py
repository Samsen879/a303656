#!/usr/bin/env python3
"""Bounded, restartable per-parent q=8 ninth-layer replay from pinned #345 inputs."""
import argparse
import ast
from hashlib import sha1, sha256
from itertools import product
import json
import os
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "q8-inputs.json"
P = 11
LEDGER_PIN = "52fcfbed273e6c644e9a56e38ca04c03d4725c99"
CANONICAL = "c7781f5eb5490bcb0a13ef09c1618901cdba23d404c401e67a502cc7f9d41a3e"


def need(condition, message):
    if not condition:
        raise SystemExit(message)


def packed(value):
    return (json.dumps(value, separators=(",", ":"))+"\n").encode()


def digest(data):
    return sha256(data).hexdigest()


def blob(data):
    return sha1(f"blob {len(data)}\0".encode()+data).hexdigest()


def pins(root):
    rows = json.loads(MANIFEST.read_bytes())
    need(len(rows) == len({row["path"] for row in rows}) == 18, "invalid manifest")
    paths = {}
    for row in rows:
        rel = Path(row["path"])
        need(not rel.is_absolute() and ".." not in rel.parts, f"invalid input path {rel}")
        src = root / rel
        need(src.is_file(), f"preflight: missing {rel}")
        need(blob(src.read_bytes()) == row["git_blob"], f"preflight: wrong Git blob {rel}")
        paths[rel.name] = src
    need(len(paths) == 18, "ambiguous input filenames")
    anchor = root / "a303656-codex-audit/evidence/693/input-345"
    need(anchor.is_file(), "preflight: missing a303656-codex-audit/evidence/693/input-345")
    data = anchor.read_bytes()
    need(blob(data) == LEDGER_PIN, "preflight: wrong #345 parent anchor")
    parents = [ast.literal_eval(line[7:]) for line in data.decode().splitlines()]
    need(len(parents) == 121 and digest(packed(parents)) == CANONICAL,
         "preflight: wrong canonical parent ledger")
    return paths, {r[1]: r[3] for r in parents if r[0] == 8}


def stamp():
    return digest(packed([digest(MANIFEST.read_bytes()), LEDGER_PIN, blob(Path(__file__).read_bytes())]))


def replace_once(s, old, new):
    need(s.count(old) == 1, f"source seam mismatch: {old}")
    return s.replace(old, new)


def source_parts(paths):
    plane = ast.parse(paths["plane_certificate.py"].read_bytes())
    hook = next(n for n in plane.body if isinstance(n, ast.FunctionDef) and n.name == "physical")
    return ast.Module(body=[hook], type_ignores=[])


def prepare(paths, alpha, capture, commit):
    source = paths["q8_ninth.py"]
    body = source.read_text()
    body = replace_once(body, "    for alpha in range(p):", "    for alpha in _phases:")
    body = replace_once(body, "                    newcounts[rho,True]+=1",
                       "                    newcounts[rho,True]+=1\n"
                       "                    _capture(physical(restore,b,D))")
    body = replace_once(body, "        ledger.append((alpha,X,record))",
                       "        ledger.append((alpha,X,record))\n"
                       "        _commit(alpha,X,record,n9)")
    base = paths["replay.py"].parent
    frozen = paths["final_cpp_canonical.json"].parent
    sys.path[:0] = [str(base), str(frozen), str(paths["eighth_one_parent.py"].parent)]
    sys.argv = [str(source), str(frozen)]
    env = {"__name__": "pinned_q8_ninth", "_phases": [alpha],
           "_capture": capture, "_commit": commit}
    exec(compile(body, str(source), "exec"), env)
    exec(compile(source_parts(paths), str(paths["plane_certificate.py"]), "exec"), env)
    return env


def expected_parent(env, alpha, parents):
    r = env["r"]
    x = env["red"](r.shift(env["x1"], env["T"].right,
                           r.shift(env["A"], [env["B"], env["C"]], (alpha, (8+3*alpha)%P)), P), P**2)
    need(x == parents[alpha], "canonical q=8 parent mismatch")
    need(env["F"](x, P**2) == (0,)*33, "original parent has nonzero residual")
    return x


def envelope(payload):
    return {"payload": payload, "sha256": digest(packed(payload))}


def load_checked(path):
    seal = json.loads(path.read_bytes())
    need(envelope(seal["payload"]) == seal, f"invalid snapshot checksum: {path.name}")
    return seal["payload"]


def save_once(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".q8-", delete=False) as f:
        temp = Path(f.name)
        try:
            f.write(packed(envelope(payload)))
            f.flush()
            os.fsync(f.fileno())
            try:
                os.link(temp, path)
            except FileExistsError:
                need(load_checked(path) == json.loads(packed(payload)),
                     f"conflicting committed file: {path.name}")
        finally:
            temp.unlink(missing_ok=True)


def validate_phase(payload, alpha, parent):
    need(payload["schema"] == "345-q8-ninth-phase-v1" and payload["inputs"] == stamp()
         and payload["alpha"] == alpha and tuple(payload["parent"]) == parent,
         "checkpoint identity mismatch")
    need(payload["n9"] == 2*P**32, "wrong committed ninth-layer count")
    rows = payload["record"]
    need([tuple(row[0]) for row in rows] == list(product(range(P), repeat=2)),
         "incomplete 121-block record")
    planes = [tuple(map(tuple, plane)) for plane in payload["planes"]]
    need(len(set(planes)) == len(planes) == 22 and all(len(set(plane)) == P**2 for plane in planes)
         and len({point for plane in planes for point in plane}) == 22*P**2,
         "wrong 22 physical plane partitions")


def phase(args, paths, parents):
    alpha = args.alpha
    destination = args.output / f"alpha-{alpha:02}.json"
    if destination.exists():
        validate_phase(load_checked(destination), alpha, parents[alpha])
        print(f"reused alpha={alpha} verified committed checkpoint")
        return
    planes = []

    def commit(i, parent, record, n9):
        payload = {"schema": "345-q8-ninth-phase-v1", "inputs": stamp(), "alpha": i,
                   "parent": parent, "n9": n9, "record": record, "planes": sorted(planes)}
        validate_phase(payload, alpha, parents[alpha])
        save_once(destination, payload)

    env = prepare(paths, alpha, planes.append, commit)
    expected_parent(env, alpha, parents)
    env["run"]()
    validate_phase(load_checked(destination), alpha, parents[alpha])
    print(f"committed alpha={alpha} blocks=121 planes=22 sha256={digest(destination.read_bytes())}")


def probe(args, paths, parents):
    alpha = args.alpha
    env = prepare(paths, alpha, None, None)
    x = expected_parent(env, alpha, parents)
    jet = env["s"].central_jet(env["F"], x, P)
    rank = env["r"].Frame(jet, 32).rank
    need(rank == 25, "unexpected original Jacobian rank")
    payload = {"schema": "345-q8-ninth-parent-control-v1", "inputs": stamp(),
               "q": 8, "alpha": alpha, "parent": x, "modulus": P**2,
               "residual": [0]*33, "jacobian_rank": rank}
    save_once(args.output, payload)
    need(load_checked(args.output) == json.loads(packed(payload)), "probe readback mismatch")
    print(f"parent control q=8 alpha={alpha} mod=121 rows=33 rank=25 sha256={digest(args.output.read_bytes())}")


def main():
    need(__debug__, "assertions must be enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-root", type=Path, required=True)
    sub = parser.add_subparsers(dest="mode", required=True)
    sub.add_parser("preflight")
    for name in ("probe", "phase"):
        p = sub.add_parser(name)
        p.add_argument("--alpha", type=int, required=True, choices=range(P))
        p.add_argument("--output", type=Path, required=True)
    status = sub.add_parser("status")
    status.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    paths, parents = pins(args.input_root.resolve())
    if args.mode == "preflight":
        print(f"preflight: {len(paths)} frozen generation inputs plus parent anchor verified")
    elif args.mode == "status":
        committed = []
        for alpha in range(P):
            f = args.output / f"alpha-{alpha:02}.json"
            if f.exists():
                validate_phase(load_checked(f), alpha, parents[alpha])
                committed.append(alpha)
        print(f"verified committed alphas={committed}; pending={sorted(set(range(P))-set(committed))}")
    elif args.mode == "phase":
        phase(args, paths, parents)
    else:
        probe(args, paths, parents)


if __name__ == "__main__":
    main()
