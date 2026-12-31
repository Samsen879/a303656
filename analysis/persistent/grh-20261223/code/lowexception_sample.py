# Replay here: python3 -I -B -S code/lowexception_sample.py
# Exact labels sharing a verified cross-top order D for every odd C up to 503.
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_low import R,P,S,A,parse,weight,fact,gamma16,ceil
from lowexception_near import one_axis
def read():
    groups=defaultdict(dict);owners=set()
    for mode in ("low","early"):
        for path in sorted(R.glob("lowexception_"+mode+"_[0-9]*.txt")):
            conf,data,_=parse(path)
            for p,(w,s,q,h,g,e) in data.items():
                D=lcm(h,g)
                c=(p-1)//(2*D)
                assert 2*c*D+1==p and D>300001 and max(fact(D))==q
                assert p not in owners
                owners.add(p)
                groups[D][c]=(h,g)
            end=conf[1]
        assert end==503
    return groups,owners
def check():
    groups,owners=read()
    wheel=prod(P)
    tests=[0]*5
    print("scope",len(owners),len(groups),max(len(v) for v in groups.values()))
    counts=Counter();rich=Counter();extra=0;repeated=0
    more=0;maxrow=0;example=0;price=0;gamma=0;classes=Counter()
    for D in sorted(groups):
        f=fact(D);q=max(f)
        hits={}
        for c in range(1,504,2):
            p=2*D*c+1
            if p<=1<<41:continue
            tests[0]+=1
            if gcd(p,wheel)!=1:continue
            tests[1]+=1
            if pow(9,D,p)!=1:continue
            tests[2]+=1
            if pow(25,D,p)!=1:continue
            tests[3]+=1
            if any(gcd(p,pow(9,D//ell,p)-1,pow(25,D//ell,p)-1)!=1 for ell in f):continue
            tests[4]+=1
            h=one_axis(9,D,p,f);g=one_axis(25,D,p,f)
            assert lcm(h,g)==D and p<(2*D+1)**2 and p<1<<256 and p%4==3
            hits[c]=(h,g)
        for c,z in groups[D].items():
            if c<=503:assert hits[c]==z
            else:hits[c]=z
        n=len(hits)
        counts[n]+=1
        classes[min(9,len(f)),int(n>1)]+=1
        if n>1:repeated+=1
        if n>maxrow:
            maxrow=n
            print("max",n,D,q,*sorted(hits))
        if n>1 and example<2:
            for c,(h,g) in sorted(hits.items()):
                print("example",D,2*c*D+1,c,q,h,g)
            example+=1
        G=sum(gamma16(h,g) for h,g in hits.values())
        rich[D]=G
        y=weight([p for p in f if p!=q])
        for c,(h,g) in sorted(hits.items()):
            p=2*D*c+1
            if p in owners:continue
            more+=1
            gam=gamma16(h,g)
            gamma+=int(gam>16)
            x=ceil(S*gam*y/(16*D));price+=x
            M=c*D
            if M<=1<<52:continue
            if M<=1<<56 and all(c%t for t in range(251,504,2) if all(t%l for l in P if l*l<=t)):continue
            extra+=x
            print("outside",D,p,c,q,h,g,gam,x)
    print("tests",*tests)
    print("counts",*(str(n)+"="+str(counts[n]) for n in sorted(counts)))
    for k in range(1,10):
        print("class",k,classes[k,0],classes[k,1])
    d=max(rich,key=rich.get)
    print("multiplicity",repeated,maxrow,d,rich[d])
    print("additional",more,gamma,price,extra,ceil(F(5*A*price,S)),ceil(F(5*A*extra,S)))
if __name__=="__main__":
    assert __debug__
    check()
