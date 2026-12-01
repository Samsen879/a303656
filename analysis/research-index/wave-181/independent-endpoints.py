"""Evaluate signed bands in the centered prime basis on literal cell points."""
from fractions import Fraction as F
from math import gcd,isqrt

X=5**2880
s,t=3**1000+5**224,3**2000+5**296
M,D,p,q=1512,725,19,31
x,Y=3*X//5+5,M*8192+17
ps=[z for z in range(7,D+1,4) if gcd(z,M)==1 and all(z%d for d in range(2,isqrt(z)+1))]
g={z:F(2-int((t-s)%z==0),z) for z in ps}
w={z:g[z]/(1-g[z]) for z in ps}
div={1:((),F(1))}
for z in ps:
    div.update({z*d:(fs+(z,),a*w[z]) for d,(fs,a) in list(div.items()) if z*d<=D})
G=sum(a for _,a in div.values())
small=[d for d in div if gcd(d,p*q)==1]
lo,hi=D//(p*q),D//q
W=sum(div[d][1] for d in small if lo<d<=hi)/(p*q*G*G)
R=sum(div[d][1] for d in small if D//p<d<=D)/(p*q*G*G)
rows=[]
for r in (287,1043):
    low,high=(x-r)//M,(x+Y-r)//M
    ap=(s-r)*pow(M,-1,p)%p
    aq=(t-r)*pow(M,-1,q)%q
    j0=ap+p*((aq-ap)*pow(p,-1,q)%q)
    j0+=(p*q)*((low-j0)//(p*q)+1)
    sums=[F(0)]*3
    hits=0
    for j in range(j0, high+1,p*q):
        n=r+M*j
        assert x<n<=x+Y and (n-s)%p==(n-t)%q==0
        vals={1:F(1)}
        Z={z:(g[z]-int((n-s)*(n-t)%z==0))/(1-g[z]) for z in ps}
        for d,(fs,_) in div.items():
            if fs:
                vals[d]=vals[d//fs[-1]]*Z[fs[-1]]
        lam=sum(vals.values())/G
        H=-sum(vals[d] for d in small if lo<d<=hi)/G
        plus=sum(vals[d] for d in small if D//p<d<=D)/G
        assert lam==H+plus
        sums=[u+v for u,v in zip(sums,(lam*H,H*H,lam*lam))]
        hits+=1
    A,B,C=sums
    assert 0<A*A<=B*C
    rows.append((r%216,high-low,hits,*(int(10**6*v) for v in (W,R,A,B,C))))
assert rows==[(71,8192,14,108,224,1294234,1320477,3340513),
              (179,8192,14,108,224,544742,575435,4461907)]
# Rigorous lower bound on the illustrative deducted coefficient.
ln2=2*sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(8))
assert F(31415,10000)*F(5,1000)*ln2/(16*F(49,100)**2*1000)>F(28,10**7)
print("centered signed-band physical endpoints",rows)
