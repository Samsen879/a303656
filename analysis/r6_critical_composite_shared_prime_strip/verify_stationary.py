from collections import Counter
from itertools import product

def vanishes(v,N,p):
    m=N//p
    return all(len({v[j+l*m] for l in range(p)})==1 for j in range(m))

p,g,n,i=5,1,6,2
for h in (2,3,4):
    N=p**h; B=p**(h//2); e=h-1; s=p**e; a=-n%N
    P=N//p
    def w(t):
        # Real exact b-root set and original gate's phase increment.
        c=-n*pow(t,-1,p)%p
        brute={z for z in range(p)
               if (((g*t)**2+c*c+z*z-12)*((g*t)**2+c*c+z*z+12))%p==0}
        roots={(u*i*g*t+v*i*c)%p for u,v in product((-1,1),repeat=2)}
        assert brute==roots
        return [(z*pow(t,-1,p)%p)*P for z in roots]
    weights={t:w(t) for t in range(1,p)}
    for jt in range(N):
        diff=Counter()
        for u in range(1,N):
            if u%p:
                phase=jt*u+a*pow(u,-1,N)
                for z in weights[u%p]: diff[(phase+z)%N]+=1
        for t in range(1,B):
            if t%p==0:continue
            t1=pow(t,-1,N)
            ell=jt-a*t1*t1
            if ell%B: continue
            # The linear term only survives at stationary addresses.
            phase=jt*t+a*t1
            if h%2==0:
                for z in weights[t%p]: diff[(phase+z)%N]-=B
            else:
                for v in range(p):
                    term=phase+B*v*ell+B*B*v*v*a*t1**3
                    for z in weights[t%p]:diff[(term+z)%N]-=B
        assert vanishes(diff,N,p)
    print("active shared exponent",h,"all twists",N)
for q in range(1,p):
    for l in range(p):
        gauss=[(q*t*t+l*t)%p for t in range(p)]
        delta=Counter((u-v)%p for u,v in product(gauss,repeat=2))
        delta[0]-=p
        assert vanishes(delta,p,p)
print("PASS exact quadratic Gauss magnitude")
