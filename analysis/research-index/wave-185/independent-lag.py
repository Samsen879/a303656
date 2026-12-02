"""Use an inert-prime sieve on the physical rows and check both orientations."""
from math import isqrt

x=50_000_005
M=216
Y=M*257+17
s,t=3**8+5**8,3**16+5**8
lim=isqrt(x+Y)
p=bytearray([1])*(lim+1)
p[0:2]=b'\0\0'
for q in range(2,isqrt(lim)+1):
    if p[q]:
        p[q*q::q]=bytes((lim-q*q)//q+1)
inert=[q for q in range(3,lim+1,4) if p[q]]

for r,expected in ((71,(56,625,58,-11)),(179,(62,623,45,76))):
    first=x+1+(r-x-1)%M
    row=list(range(first,x+Y+1,M))
    assert len(row)==257 and all((n-s)%4==1 and (n-t)%4==1 for n in row)
    a=[int(all((n-s)%q for q in inert)) for n in row]
    b=[]
    for n in row:
        m=n-t
        valid=True
        for q in inert:
            if q*q>m:
                break
            v=0
            while m%q==0:
                m//=q
                v+=1
            valid &= (v%2==0)
        b.append(int(valid and m%4!=3))
    T=len(row)
    product=[v*w for v,w in zip(a,b)]
    zero=sum(product)
    paired={}
    both=0
    for lag in range(0,42,7):
        idx=range(T-lag)
        ab=sum(a[j]*b[j+lag] for j in idx)
        ba=sum(b[j]*a[j+lag] for j in idx)
        retained=sum(product[:T-lag])+sum(product[lag:])
        disp=sum((a[j+lag]-a[j])*(b[j+lag]-b[j]) for j in idx)
        assert disp==retained-ab-ba
        paired[lag]=(ab,ba,retained,disp)
        both+=disp
    got=(zero,sum(u+v for u,v,_,_ in paired.values()),
         12*zero-sum(c for _,_,c,_ in paired.values()),both)
    assert got==expected
    print(r,T,*got)
