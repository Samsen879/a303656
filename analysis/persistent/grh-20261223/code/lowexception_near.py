# Replay including the temporary tiny inputs: bash code/lowexception_replay.sh verify
# Rebuild the short test by dividing M by its largest prime and scanning the quotient.
from math import prod,gcd,isqrt,lcm
from pathlib import Path
from collections import defaultdict
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_low import P,Q,R,fk,fact,weight,gamma16,ceil
from fractions import Fraction as F
S=1<<76
def parse(path):
    out={}
    for x in path.read_text().splitlines():
        t,*row=x.split()
        s,j,*a=map(int,row)
        assert t=="near" and s in Q and len(a)==10 and (s,j) not in out
        out[s,j]=a
    return out
def one_axis(b,m,p,ff):
    h=1
    for t,k in ff.items():
        z=1
        while z<t**k and pow(b,z*(m//t**k),p)!=1:z*=t
        h*=z
    return h
def price(ff,gam,d):
    z=ff.copy()
    del z[max(z)]
    return ceil(F(S*gam,16*d)*weight(z))
def tiny():
    rows=parse(Path(".work/lowexception_near_test.txt"))
    quick=parse(Path(".work/lowexception_near_quick.txt"))
    l,h,e=12,24,21
    assert sorted(rows)==[(s,j) for s in Q for j in range(l+1,h+1)]
    assert set(rows)==set(quick)
    for k,a in rows.items():
        assert quick[k]==[0]+a[1:4]+[0]*5+[a[-1]]
    y=(1<<h)//37
    top=bytearray(y+1)
    for t in P:
        for m in range(t,y+1,t*2):top[m]=t
    ok=bytearray(y+1);ok[1]=1
    for n in range(3,y+1,2):
        t=top[n]
        if t:ok[n]=ok[n//t]
    trig=prod(t for t in P if t<=97)
    reference=0;subtle=0
    for s in Q:
        z={j:[int(j<=e)]+[0]*9 for j in range(l+1,h+1)}
        for n in range(1,(1<<h)//s+1,2):
            if not ok[n] or top[n]>s:continue
            m=n*s;j=m.bit_length()
            if j<=l:continue
            a=z[j];a[1]+=1
            p=2*m+1
            if gcd(p,trig)!=1:continue
            a[2]+=1
            if pow(2,m,p)!=(1 if p%8==7 else p-1):continue
            a[3]+=1
            ff=fact(m)
            a[9]+=price(ff,16,m)
            if j>e:continue
            H,G=[one_axis(b,m,p,ff) for b in (9,25)]
            if reference<5000:
                if fk.is_inert(p):
                    assert (H,G)==fk.periods(p)
                    reference+=1
                else:subtle+=1
            d=lcm(H,G)
            fd=fact(d)
            q=max(fd,default=1)
            if q<37:continue
            gam=gamma16(H,G)
            a[4]+=1;a[5]+=(q<s);a[6]+=(d<m);a[7]+=(gam>16)
            a[8]+=price(fd,gam,d)
        for j,a in z.items():assert rows[s,j]==a
    print("toy",len(rows),reference,subtle,*list(map(sum,zip(*rows.values())))[1:])
def read():
    rows={}
    for path in sorted(R.glob("lowexception_near_[0-9]*.txt")):
        block=parse(path)
        assert rows.keys().isdisjoint(block)
        rows.update(block)
    h=max(j for s,j in rows)
    e=max([j for (s,j),a in rows.items() if a[0]]+[46])
    original={}
    for line in (R/"lowexception_nearcounts.txt").read_text().splitlines():
        q,_,_,*v=map(int,line.split())
        original[q]=v
    assert sorted(rows)==[(s,j) for s in Q for j in range(47,h+1)]
    for (s,j),a in rows.items():
        assert a[1]==original[s][j-47]
        assert a[0]==int(j<=e) and a[1]>=a[2]>=a[3]>=a[4]>=a[6]>=a[5]>=0
        assert a[4]>=a[7]>=0 and a[8]>=0 and a[9]>=0
    return e,h,rows
def show():
    e,h,rows=read()
    print("mode",e,h,S)
    for j in range(47,h+1):
        print("window",j,*list(map(sum,zip(*(rows[s,j] for s in Q))))[1:])
    for a,b in [(37,97),(101,149),(151,199),(211,241),(37,241)]:
        print("range",a,b,*list(map(sum,zip(*(x for (s,j),x in rows.items() if a<=s<=b))))[1:])
if __name__=="__main__":
    assert __debug__
    tiny()
    if len(sys.argv)==1:show()
