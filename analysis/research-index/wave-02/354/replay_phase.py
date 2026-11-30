"""Run a single original #354 phase, preserving all original phase assertions."""
import argparse
from pathlib import Path
import json
from math import gcd, prod
import os
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stack", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("c", type=int)
    parser.add_argument("d", type=int)
    args = parser.parse_args()
    receipt = args.receipt.read_text().splitlines()
    stack = args.stack.resolve()
    sys.path.insert(0, str(stack))
    os.chdir(stack)
    import cert74 as cert

    phase = (args.c, args.d)
    rows_seen = []
    original_show = cert.show

    def show(actual_phase, rows, fail=()):
        assert actual_phase == phase and not fail
        original_show(actual_phase, rows, fail)
        minimum = min((margin, n, domain) for n, (margin, domain) in rows.items())
        assert f"{phase} covered 133 uncovered () minimum {minimum}" in receipt
        assert list(rows) == list(range(133))
        rows_seen.extend((n, margin, domain) for n, (margin, domain) in rows.items())

    cert.show = show
    W, G, S, P = cert.W, cert.G, cert.S, cert.P
    R, _, _ = W.base()
    assert len(S) == 68 and S == G.S | {223} and W.SIX <= S <= W.columns().keys()
    assert (R[7], R[19]) == ((3, 1), (9, 1))
    assert all(pow(5, 18, p) == 1 for p in (7, 19))
    assert gcd(9, 5 * 203) == 1
    assert P.mask(5 * 7 * 29, tuple(map(prod, P.REFINED))) == 50
    assert set(W.sign_counts()[1, d] for d in range(18)) == {87}

    if phase in cert.REST or phase in cert.ORDER:
        domains = cert.FIVE if phase in cert.REST else cert.ORB
        scores = cert.batch((phase,), domains)[phase]
        show(phase, cert.coverage(phase, scores))
    elif phase == cert.P14:
        cert.hypergraph()
    elif phase in cert.GUARDS:
        cert.GUARDS = {phase: cert.GUARDS[phase]}
        cert.guarded()
    else:
        parser.error("Expected a phase other than (1,0), which passed in wave one.")
    assert len(rows_seen) == 133
    module_paths = sorted({
        str(Path(module.__file__).resolve().relative_to(stack))
        for module in sys.modules.values()
        if getattr(module, "__file__", None) and Path(module.__file__).resolve().is_relative_to(stack)
    })
    result = {"phase": phase, "rows": rows_seen, "stack_modules": module_paths}
    print("ROWS_JSON", json.dumps(result, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
