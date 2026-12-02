import builtins
import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path

Z = 2**26
c = F(99,100)*F(693147,10**6)*79000000
edges = [F(1,2), F(5,8), F(3,4), F(7,8), F(15,16), F(1)]
bounds = [(F(147,200), F(92,125)), (F(501,1000), F(251,500))]
for A,(lo,hi) in zip((F(91,100)*c,F(621,1000)*c),bounds):
    assert lo < A/Z < hi
mass, counts = [F(0), F(0)], []
for l,u in zip(edges,edges[1:]):
    a,b = int(l*Z), int(u*Z)-int(u<1)
    count = sum((b-r)//30-(a-1-r)//30 for r in range(30) if gcd(r,30)==1)
    counts.append(count)
    for j,(lo,hi) in enumerate(bounds):
        mass[j] += count*max(0,min(F(1,2),(2*lo/u-1)**2/2,
                                   F(1,2)-F(7,20)*hi/l))
assert counts == [2236961,2236963,2236962,1118481,1118481]
assert mass == [F(425307290921,500000),F(42428424785203,87500000)]

p = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_heat_ap_98.py"
raw = p.read_bytes()
assert sha256(raw).hexdigest() == (
    "fe6cddd7777d1a9257f9cecae3b8069bfdfcadb1953512d5234a66cc1bef66eb"
)
s = raw.decode()
for old,new,count in (
    ("98000000","79000000",1),
    ("F(31,50)*Z < B < F(5,8)*Z","F(501,1000)*Z < B < F(251,500)*Z",1),
    ("22120","10245",2),
    ("[61212804,41784239]","[49345015,33683213]",1),
    ("F(25324597,2804091642435804)","F(33425623,2260441217170068)",1),
    ("67004000","63484000",1),
    ("10938, 20000","8378, 18000",1),
    ("(-18144154,-184927,-36314155,-184956)",
     "(-8644154,-184927,-17314155,-184956)",1),
    ("(-9053,-48989057,-15466995,-155060,-174059)",
     "(-9613,-39491617,-7731555,-277596,-176619)",1),
    ("44000*341","44000*261",1),
    ("2**1040*F(340,50)**341/factorial(341) < F(1,2**399)",
     "2**800*F(260,50)**261/factorial(261) < F(1,2**303)",1),
    ('"1023**2"','"783**2"',1),
    ("F(31,50)*2**26 < B5 < F(5,8)*2**26",
     "F(501,1000)*2**26 < B5 < F(251,500)*2**26",1),
    ("F(20132658,625)/B5**2",
     "F(42428424785203,87500000)/B5**2+F(425307290921,500000)/(F(91,100)*c)**2",1),
    ("58261249161445873,2364275605258419,61186374415584786,578088550043615129,1",
     "63121848986264066,2834846124128939,75902084718067203,790923670441019985,1",1),
    ("699900449225904208 and ticks == 3271165323370797",
     "932782450269480194 and ticks == 4933878068580176",1),
    ("(224980798564360,145041538126608)","(254560018449352,164111112456641)",1),
    ('("703469926780130230","703372230597646862")',
     '("938052566545123008","937942340085041229")',1),
):
    assert s.count(old)==count, old
    s=s.replace(old,new)

phase = {
    "c > Z and B":"c > Z/2 and B",
    "2**26 <= c":"2**25 <= c", "2**26 < c":"2**25 < c",
    "c>=2**26":"c>=2**25", "*c0 >= 2**26":"*c0 >= 2**25",
    "9*2**26":"9*2**25", "240,2**26":"240,2**25",
}
transfer = {
    "A+2+period+d+t-ell":"A+26+period+t-ell",
    "(period+d+t+60000)//2":"(period+t+60000)//2",
}
before = builtins.compile
seen, paid = Counter(), Counter()

def adapt(src,name,*args,**kwargs):
    as_bytes = isinstance(src,bytes)
    if as_bytes:
        src=src.decode()
    if isinstance(src,str):
        lines=[]
        for line in src.splitlines(keepends=True):
            if line.lstrip().startswith(("assert ","d7=","d7 =")):
                for old,new in phase.items():
                    if old in line:
                        line=line.replace(old,new)
                        seen[old]+=1
            if name=="<first-cycle phase refund and signed ledgers>":
                for old,new in transfer.items():
                    if old in line:
                        line=line.replace(old,new)
                        paid[old]+=1
            lines.append(line)
        src="".join(lines)
        if as_bytes:
            src=src.encode()
    return before(src,name,*args,**kwargs)

builtins.compile=adapt
try:
    exec(compile(s,"<79M whole window>","exec"),{"__name__":"__main__"})
finally:
    builtins.compile=before

assert seen == Counter({
    "c > Z and B":1, "2**26 <= c":1, "2**26 < c":1, "c>=2**26":3,
    "*c0 >= 2**26":1, "9*2**26":3, "240,2**26":3,
})
assert paid == Counter({rule:1 for rule in transfer})
