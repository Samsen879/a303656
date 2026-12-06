from math import prod
from pathlib import Path
from sys import argv

def check(ok):
    if not ok: raise ArithmeticError("certificate failed")
path=Path(argv[1])
def rows(name):
    return [tuple(map(int,l.split())) for l in (path/name).read_text().splitlines()]
H=[rows(f"shift{s}.txt") for s in (2,6,10)]
L=rows("low6.txt")
h=sorted({r[1] for t in H for r in t})
check(h[:3]==[50291,50497,50591] and h[-1]==99839 and len(h)==291)
check(len({r[1] for r in H[1]})==89 and len({r[1] for r in L})==48)
D=331*prod(r[1] for r in H[1])*prod(r[1] for r in L)
check(D.bit_length()==2049)
for r,bits in ((1,2050),(89,2138),(45,2094)):
    a,b=D*(2*h[0])**r,(h[0]+1)**r
    check(((a+b-1)//b).bit_length()==bits)
check(2*prod(h[:2])-1==5079089253 and 2*prod(h[:3])-1==256956204449113)
R=((198179,99089,91534,52046),(199379,99689,69775,134432),(1582351,98897,21734,168007))
check(all(r in t for r,t in zip(R,H)) and len({x for row in R for x in row[:2]})==6)
check(min(r[1] for r in R)==98897 and 2*98897-1==197793)
print("native threshold bit lengths 2050, 2138, 2094; direct smooth rows verified")
