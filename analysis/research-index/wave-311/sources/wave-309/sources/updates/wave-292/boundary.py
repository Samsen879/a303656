"""Run the exact boundary cases through both pinned allocation implementations."""
from hashlib import sha256
from pathlib import Path

p = Path(__file__).resolve().parent / "window_family.py"
raw = p.read_bytes()
assert sha256(raw).hexdigest() == "e0554461d2ae9f709543a3c8f5cd8ae65e32e2b260c52bef70091f9567039dc3"
text = raw.decode()
changes = (
    ("    for s in range(57,78):", """    for s, tail, expected in (
        (61, 0, None), (62, 0, 1366974214),
        (62, 559602291, 1453057498), (62, 559602292, 1453057499),
    ):"""),
    ('        ns["TEST_BH"]=bh', '        bh = F(tail,10**24)\n        ns["TEST_BH"]=bh'),
    ('        if s in checks: assert other["cap"]==checks[s], (s,other["cap"],checks[s])',
     '        assert value == expected if expected is not None else value > 1453057498'),
)
for before, after in changes:
    assert text.count(before) == 1
    text = text.replace(before, after)
env = {"__name__": "audit", "__file__": str(p)}
exec(compile(text, str(p), "exec"), env)
env["gates"]()
