"""Instrument the pinned merger and replace only #672's two early census calls."""
import hashlib
import json
from pathlib import Path
import runpy
import sys
import time


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"Unexpected source anchor: {old!r}")
    return source.replace(old, new, 1)


def replay_merger(merger, ledger):
    source = merger.read_text()
    patch = '''
    if n == 672:
        old = b"    n3,parents = r.canonical_parents(F,R,x1)\\n    rec = [(X,*r.fifth_count(F,R,X)) for X in parents]"
        new = b"    n3,parents,rec = load_census()"
        data = replace_once(data, old, new)
        ctx["load_census"] = load_census
    print("STAGE start", n, flush=True)
    start = monotonic()
'''
    source = replace_once(source, '    saved = sys.argv', patch + '    saved = sys.argv')
    source = replace_once(source, '    print("replayed",n,flush=True)',
                          '    print("STAGE pass", n, round(monotonic()-start, 3), flush=True)')
    source = replace_once(source, '        with redirect_stdout(StringIO()):',
                          '        with redirect_stdout(stage_log(n)):')
    source += '''
print("DIGESTS", r.digest(sorted(H.items())), sha256(depths).hexdigest(),
      sha256(chart+depths).hexdigest(), flush=True)
'''

    def load_census():
        data = json.loads(ledger.read_bytes())
        if data["index"] != 76 or len(data["summary"]) != 6:
            raise ValueError("Wrong census ledger")
        n3, count, fifth, roots, parent_digest, record_digest = data["summary"]
        parents = [tuple(row) for row in data["parents"]]
        records = [(tuple(x), rank, n) for x, rank, n in data["records"]]
        assert n3 == 1771561 and count == len(parents) == len(records) == 3761
        assert parents == sorted(set(parents)) == [x for x, _, _ in records]
        assert fifth == sum(n > 0 for _, _, n in records) == 1332
        assert roots == sum(n for _, _, n in records) == 88135809253478853436812
        for value, expected in ((parents, parent_digest), (records, record_digest)):
            payload = (json.dumps(value, separators=(",", ":")) + "\n").encode("ascii")
            assert hashlib.sha256(payload).hexdigest() == expected
        return n3, parents, records

    def stage_log(number):
        return ledger.with_name(f"stage-{number}.stdout").open("w", buffering=1)

    # Stage logs are closed before continuing because redirect_stdout only restores stdout.
    from contextlib import contextmanager
    @contextmanager
    def redirect_to_stage(file):
        from contextlib import redirect_stdout
        with file, redirect_stdout(file):
            yield

    source = replace_once(source, "with redirect_stdout(stage_log(n)):", "with redirect_to_stage(stage_log(n)):")
    exec(compile(source, str(merger), "exec"), {
        "__name__": "__main__", "__file__": str(merger),
        "replace_once": replace_once, "load_census": load_census,
        "monotonic": time.monotonic, "stage_log": stage_log,
        "redirect_to_stage": redirect_to_stage,
    })


if __name__ == "__main__":
    merger = Path(sys.argv.pop(1)).resolve()
    ledger = Path(sys.argv.pop(1)).resolve()
    sys.argv[0] = str(merger)
    replay_merger(merger, ledger)
