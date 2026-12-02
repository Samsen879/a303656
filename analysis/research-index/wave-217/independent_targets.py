"""Decode the join addresses, checking exact squared lengths and row masks."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import os
import sys

root=Path.cwd()
src=root/"sources/2049"
ns={}
sys.argv=["release.py","catalog"]
os.chdir(src)
try:
    code=Path("release.py").read_text().split("\nbot,top=window(A,S)")[0]
    with redirect_stdout(StringIO()):
        exec(compile(code,"release.py","exec"),ns)
finally:
    os.chdir(root)

A,S,B,C,E,F,I=(ns[k] for k in ("A","S","B","C","E","F","I"))
P=5301533
H=25+B*B
entries=[tuple(map(int,line.split()[1:]))
         for line in (src/"receipt.txt").read_text().splitlines() if line.startswith("five ")]
assert len(entries)==14
assert tuple((q,len(ds)) for q,ds in ns["cases"])==(
    (647746,48),(647750,48),(4749415,87),(4749411,51),(4749419,36))

def decode(menu,code):
    place=1
    out=1
    for q,e in menu:
        digit=code//place%(e+1)
        out*=q**digit
        place*=e+1
    assert 0<=code<place
    return out

def checks(a,d):
    s,ar=divmod(A,a)
    t,dr=divmod(S,d)
    assert ar==dr==0 and (s-a)%2==(t-d)%2==0
    x,y=(s-a)//2,(t-d)//2
    U=B+2*(x*x+y*y)
    assert a*a+s*s+d*d+t*t==2*U and (U%64,U%3)==(27,2)
    assert H<25+U*U<=2*H
    p1=(x*x+y*y)*((x+a)**2+(y+d)**2)
    p2=((x+a)**2+y*y)*(x*x+(y+d)**2)
    assert 4*p1==U*U-B*B and 4*p2==U*U-C*C
    bits=[]
    for j,q in enumerate(F,1):
        r=[(U*U-pow(3,e,q*q))%(q*q) for e in E]
        expected=[i for i in range(1,8) if (i&j).bit_count()%2]
        if all(r) and [i for i,v in enumerate(r,1) if v%q==0]==expected:
            bits.append(q)
    bad=tuple(q for q in I if any((U*U-pow(3,e,q))%q==0 for e in E))
    return U,bits,bad

def minus(ch,l,r):
    return ns["ks"][ch]*decode(ns["hh"][0],l)*decode(ns["hh"][1],r)

heights={}
for k,ch,l,r,i,tag in entries:
    ell,ds=ns["cases"][k]
    a,d=minus(ch,l,r),ds[i]
    U,bits,bad=checks(a,d)
    assert (a*a+(A//a)**2)%P==ell
    assert U%2**32==tag and U%P in (1,P-1)
    assert bits==[73,1181,29,53,P] and not bad and tag not in heights
    heights[tag]=10000*(25+U*U)//H
    print(tag,U%P,heights[tag],tuple(U%(q*q) for q in bits))
assert len(heights)==14 and 465571739 not in heights
assert (heights[2766101851],heights[315579931])==(19197,10014)
for ch,l,r,px,py,k,tag,sign,trace,profile,bad in (
    (1,8039684,16908379,19792,14181,21426,2766101851,
        P-1,15574579218496,[73,1181,29,53,P],()),
    (2,25741930,15860336,32368,137,2053,315579931,
        1,22254150294256,[73,1181,29,53,P],()),
    (2,22093850,10162111,19854,16165,19133,2751798427,
        1,11273238735813,[73,1181,5501,P],(7,)),
):
    a=minus(ch,l,r)
    d=decode(ns["hp"][0],px)*decode(ns["hp"][1],py)*3**k
    U,rows,failed=checks(a,d)
    assert (U%(2**32),U%P,rows,failed)==(tag,sign,profile,bad)
    assert (a*a+(A//a)**2)%(P*P)==trace
    if tag==2751798427: assert (U*U-pow(3,E[3],53**2))%53**2==0
print("all fourteen physical targets and explicit negative verified")
