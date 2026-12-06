from collections import Counter
from hashlib import sha256
from json import loads
from pathlib import Path
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory
from shutil import copyfile

here = Path(__file__).resolve().parent
with TemporaryDirectory() as tmp:
    cwd = Path(tmp)
    work = cwd / "seed_lifting"
    work.mkdir()
    for name in ("ramified.py", "batch_finite_hensel.py", "final_cpp_canonical.json"):
        copyfile(here / "seed_lifting" / name, work / name)
    frozen = work / "final_cpp_canonical.json"
    assert sha256(frozen.read_bytes()).hexdigest() == "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"
    entries = loads(frozen.read_text())
    assert len(entries) == 97
    assert Counter(max(j for root in rows for j, v in enumerate(root) if v)
                   for rows, matrix in entries) == {0: 1, 4: 4, 6: 26, 8: 66}
    run([executable, str(work / "batch_finite_hensel.py"), str(frozen)],
        cwd=cwd, check=True)
    result = loads((work / "final_finite_hensel_batch_results.json").read_text())
    assert result["processed"] == 96
    records = [r for r in result["records"] if r["root_degree"] == 8]
    assert Counter(r["status"] for r in records) == {"NO_LIFT_121": 51, "NO_LIFT_1331": 15}
    by_root = {tuple(map(tuple, r["roots"])) for r in records}
    assert by_root == {tuple(map(tuple, rows)) for rows, _ in entries
                       if any(y[8] for y in rows)}
    for r in records:
        if r["status"] == "NO_LIFT_121":
            assert 0 < r["left_value"] < 11
        else:
            assert not r["mod1331_survivors"]
            assert len(r["all_inconsistencies"]) == r["mod121_count"] == 11**r["kernel_dim"]
    print("PASS: 66 frozen octic residues: 51 fail mod 121; 15 fail mod 1331.")
