# Replay here: python3 -I -B -S code/lowexception_index.py
# Limit the exceptional common index by its small prime factors or perfect powers.
from fractions import Fraction as F
from math import prod, gcd, isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_tail import mass,P,Q,V,S,ceil
U=128
MAX=237
R=26
CAP=(0,2,4,8,12,16,24,32,48,64)
Y=(3,7,13,31,61,97,149,199,241,503,997)
L=(12,16,32,48,64)
M=(2,3,4,6,8,12,16)
K=(16,32,64)
def primes(E):
    return [p for p in range(3,E+1,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
def smooth():
    t=[1]*(MAX*U)
    out={}
    for p in primes(997):
        n=(p**U).bit_length()-1
        for h in range(n,len(t)):
            t[h]+=t[h-n]
        if p in Y or p in Q:
            out[p]=[0]+[min(1<<(b-1),t[b*U-1]) for b in range(1,MAX+1)]
    return out
def root2(b,d):
    # All odd v >=1 with v^d < 2^b.
    z=1<<b
    h=1<<((b+d-1)//d);l=1
    while h>l+1:
        s=(l+h)//2
        if s**d<z:l=s
        else:h=s
    assert l**d<z<=h**d
    return (l+1)//2
def rough():
    p=prod(P)
    r=[]
    for a in range(max(L)):
        if a<16:
            r.append(sum(gcd(w,p)==1 for w in range((1<<a)|1,1<<(a+1),2)))
        else:
            n=1<<(a-1)
            x=n;c=F(1)
            for i,p0 in enumerate(P,1):
                c*=F(p0-1,p0)
                x=min(x,int(n*c)+(1<<i))
            r.append(x)
    return r
def classes():
    Z=smooth()
    s=Z[241]
    odd=[0]+[1<<(b-1) for b in range(1,MAX+1)]
    out={"unit":[0]+[1]*MAX}
    for y in Y:out["S"+str(y)]=Z[y]
    r=rough()
    for l in L:
        out["R"+str(l)]=[min(odd[b],sum(r[a]*s[b-a] for a in range(min(b,l)))) for b in range(MAX+1)]
    for m in M:
        out["P"+str(m)]=[0]+[min(odd[b],1+sum(root2(b,d)-1 for d in range(m,b))) for b in range(1,MAX+1)]
    rt=[0]+[root2(b,2) for b in range(1,MAX+1)]
    for k in K:
        out["K"+str(k)]=[min(odd[b],sum((1<<(a-1) if a else 1)*rt[b-a] for a in range(min(k,b)))) for b in range(MAX+1)]
    for v in out.values():
        assert len(v)==MAX+1 and all(0<x<=y for x,y in zip(v[1:],v[2:]))
    return Z,out
def test(Z,counts):
    # Direct factorization on a small range.
    B=16
    sums={s:[0]*(B+1) for s in counts}
    for n in range(1,1<<B,2):
        t=n;f={}
        for d in range(3,isqrt(n)+1,2):
            if t%d:continue
            h=0
            while not t%d:t//=d;h+=1
            f[d]=h
            if t==1:break
        if t>1:f[t]=1
        largest=max(f,default=1)
        w=prod(p**e for p,e in f.items() if p>241)
        m=gcd(*f.values())
        k=prod(p for p,e in f.items() if e%2)
        z=n.bit_length()
        sums["unit"][z]+=int(n==1)
        for y in Y:sums["S"+str(y)][z]+=int(largest<=y)
        for l in L:sums["R"+str(l)][z]+=int(w<(1<<l))
        for d in M:sums["P"+str(d)][z]+=int(n==1 or m>=d)
        for t0 in K:sums["K"+str(t0)][z]+=int(k<(1<<t0))
    for s,Ls in sums.items():
        for b in range(1,B+1):
            assert sum(Ls[:b+1])<=counts[s][b]
    print("check",1<<(B-1),len(sums)*B,len(Z))
def tier():
    out={}
    for line in Path("code/receipts/lowexception_tail.txt").read_text().splitlines():
        s,*t=line.split()
        if s=="tier":
            q,d=map(int,t[:2]);out[q]=d
    assert sorted(out)==Q
    return out
def price(z,a,h,cut):
    # All integer comparisons are in units 1/(200 V).
    def w(b):
        return z[255-b]
    y=next((b for b in range(30,cut) if 2081*w(b)*h[b]*(1<<R)<=200*V),cut)
    cost=0 if y==cut else 2081*w(y)*h[y]
    words=[];prev=0
    for power in CAP:
        t=1<<power
        b=next((b for b in range(18,y) if 5*t*w(b)*a[b]*(1<<R)<=V),y)
        words.append(b)
        if b<y:cost+=1000*(t-prev)*w(b)*a[b]
        prev=t
    assert words==sorted(words) and words[-1]<=y
    return words+[y],cost
def main():
    A=mass(3,0);H=mass(2,0)
    Z,nominal=classes();cuts=tier()
    print("parameter",U,MAX,R,S)
    print("caps",*CAP,"all")
    test(Z,nominal)
    base=0
    for s in [*nominal,"Sq"]:
        total=0;rows=[]
        for q in Q:
            z=Z[q] if s=="Sq" else nominal[s]
            a,c=price(z,A[q],H[q],cuts[q])
            total+=c;rows.append(a)
            print("cut",s,q,*a)
        base+=total
        print("range",s,ceil(F(total*S,200*V)),*map(max,zip(*rows)))
        if s in ("Sq","S241","P2","R16"):
            for lo,hi in [(37,97),(101,149),(151,199),(211,241)]:
                print("block",s,lo,hi,*map(max,zip(*(v for q,v in zip(Q,rows) if lo<=q<=hi))))
    print("price",ceil(F(base*S,200*V)))
if __name__=="__main__":
    assert __debug__
    main()
