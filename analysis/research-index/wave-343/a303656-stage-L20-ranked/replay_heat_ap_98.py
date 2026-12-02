import builtins
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

root = Path(sys.argv[1]).resolve()
path = root / "a303656-stage-L20-ranked/replay_first_cycle.py"
raw = path.read_bytes()
assert sha256(raw).hexdigest() == (
    "a27be73da013baa0e91a567734c0ab81b07335756e55eb8618e63bd94c3897e7"
)
source = raw.decode()

for old, new, count in (
    ("125000000", "98000000", 2),
    ("F(3,4)*Z < B < F(4,5)*Z", "F(31,50)*Z < B < F(5,8)*Z", 1),
    ("3*25820-400 == 265", "F(3*25820,2)-400 == 22120", 1),
    ("[78077556,53296224]", "[61212804,41784239]", 1),
    ("lengths[1] < p-1 < lengths[0]", "lengths[1] < lengths[0] < p-1", 1),
    ("F(1151051,298053962986272)", "F(25324597,2804091642435804)", 1),
    ("15230000, 17000000, 25820", "15230000, 15600000, 25820", 1),
    ("91644000", "67004000", 2),
    ('"103390","265"', '"103390","22120"', 1),
    ("29720, 40000", "10938, 20000", 1),
    ("-884998", "-184998", 1),
    ("(-30244154,-884927,-60514155,-884956)",
     "(-18144154,-184927,-36314155,-184956)", 1),
    ("(-10271,-62470275,-16608213,-1096278,-855277)",
     "(-9053,-48989057,-15466995,-155060,-174059)", 1),
    ("44000*901", "44000*341", 1),
    ("2**2720*F(900,50)**901/factorial(901) < F(1,2**884)",
     "2**1040*F(340,50)**341/factorial(341) < F(1,2**399)", 1),
    ('"2703**2"', '"1023**2"', 1),
    ("F(3,4)*2**26 < B5 < F(4,5)*2**26",
     "F(31,50)*2**26 < B5 < F(5,8)*2**26", 1),
    ("F(12303291,150)/B5**2", "F(20132658,625)/B5**2", 1),
    ("53494874452202683,1946034007959600,47970117541818472,411200975127138950,1",
     "58261249161445873,2364275605258419,61186374415584786,578088550043615129,1", 1),
    ("514612001129119706 and ticks == 1061582866683901",
     "699900449225904208 and ticks == 3271165323370797", 1),
    ("(195696308552165,126162030290963)", "(224980798564360,145041538126608)", 1),
    ('("515934208247931462","515848951517521045")',
     '("703469926780130230","703372230597646862")', 1),
):
    assert source.count(old) == count, old
    source = source.replace(old, new)

original_compile = builtins.compile
tally = Counter()
guards = {
    "3*25820+400": "(3*25820//2+400)",
    "3*25820-400": "(3*25820//2)-400",
    "3*m-400": "(3*m//2)-400",
}

def watched_compile(src, name, *args, **kwargs):
    was_bytes = isinstance(src, bytes)
    if was_bytes:
        src = src.decode()
    if isinstance(src, str):
        lines = []
        for line in src.splitlines(keepends=True):
            test = line.lstrip()
            if test.startswith("assert ") and "1600" in test:
                for old, new in guards.items():
                    if old in test:
                        assert "ell" in test or "L*2**50" in test, (name, test)
                        line = line.replace(old, new)
                        tally[name] += 1
            lines.append(line)
        src = "".join(lines)
        if was_bytes:
            src = src.encode()
    return original_compile(src, name, *args, **kwargs)

builtins.compile = watched_compile
try:
    exec(compile(source, "<phase 98 bound>", "exec"))
finally:
    builtins.compile = original_compile

assert tally == Counter({
    "max-slope gate": 2,
    "adjacent-pool gate": 2,
    **{name: 1 for name in (
        "<first-cycle phase refund and signed ledgers>",
        "<full ledger with charged signed transfer>",
        "<saturation and retained Euler>",
        "<two-reservoir thinning>",
        "<actual-full-Q adaptive replay>",
        "<pinned L20 prefix>",
        "<configured asymmetric L1/1048576>",
    )},
})
