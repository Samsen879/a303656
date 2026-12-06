"""Stage the two verified upstream source directories with one shared RouteKernel."""
from hashlib import sha256
from pathlib import Path
import sys
from json import loads
from os import environ


BASE = Path(__file__).resolve().parent
PINS = loads((BASE / 'DEPENDENCIES.json').read_text())


def require(value, description):
    if not value:
        raise ValueError(description)


def stage_sources(parent, name, variable):
    origin = Path(environ[variable]).resolve(strict=True)
    path = parent / name
    path.mkdir()
    for member, expected in PINS[name].items():
        require(Path(member).name == member, f"invalid dependency path: {member}")
        raw = (origin / member).read_bytes()
        require(sha256(raw).hexdigest() == expected, f"bad {name} source: {member}")
        (path / member).write_bytes(raw)
    return path


def main(parent):
    receipts = stage_sources(parent, "receipts", "RECEIPTS_DIR")
    gates = stage_sources(parent, "gates", "GATES_DIR")
    route = (receipts / "RouteKernel.lean").read_text()
    gate = (gates / "GateTable.lean").read_text()
    for start, end, next_end in [
        ("structure Gate where", "structure Route where", "def gatesAt"),
        ("def gatesAt", "def routeAt", "end RouteKernel"),
    ]:
        route_body = route[route.index(start):route.index(end)]
        gate_body = gate[gate.index(start):gate.index(next_end)]
        require(route_body == gate_body, f"shared RouteKernel differs at: {start}")

    merged = parent / "src"
    merged.mkdir()
    sources = list(receipts.glob("*.lean")) + [
        gates / (name + ".lean")
        for name in ("Kernel", "NativeData", "Native", "Data17", "Gate17", "Controls17", "Audit17")
    ] + [BASE / name for name in ("WindowData.lean", "Window.lean", "Bridge.lean",
                                  "BridgeControls.lean", "BridgeAudit.lean")]
    for source in sources:
        raw = source.read_bytes()
        if source.parent == gates and source.stem in ("Kernel", "NativeData"):
            require(raw.count(b"import GateTable\n") == 1, f"unexpected gate import: {source.name}")
            raw = raw.replace(b"import GateTable\n", b"import RouteKernel\n")
        target = merged / source.name
        require(not target.exists(), f"duplicate merged Lean module: {source.name}")
        target.write_bytes(raw)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
