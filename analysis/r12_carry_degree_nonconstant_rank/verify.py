from collections import Counter
from itertools import product

def h(t):
    return t**4+t**3+t*t+t

def F(x,w,y,z,p,r):
    return (p**(r-1)*x+y*y, p**(r-1)*w+z*z, y*z,
            x*x+w*w-p*(x*y+w*z)+p*p*(y*y+z*z)+p**(r+2)*(y+z))

for p in (3,5):
    target = Counter((h(u)+h(v))%p
                     for u,v in product(range(p),repeat=2)
                     if u*v==0 and (u or v))
    possible = []
    for d in range(p):
        # Restrictions to an axis of degree <=d and value zero at 0.
        arms = {
            tuple(sorted(sum(c*t**j for j,c in enumerate(a,1))%p
                         for t in range(1,p)))
            for a in product(range(p),repeat=d)
        }
        possible.append(any(Counter(a)+Counter(b)==target
                            for a,b in product(arms,repeat=2)))
    assert possible==[False]*(p-1)+[True]
    print("degree",p,possible)

    for r in (2,3):
        P,W = p**r,p**(4*r-2)
        strata = []
        for k in (1,2,3):
            q = p**(2*r+k)
            n = Counter()
            for u,v in product(range(p**k),repeat=2):
                f = F(-p*P*u*u,-p*P*v*v,P*u,P*v,p,r)
                assert f == (0,0,P*P*u*v,(p*P)**2*(h(u)+h(v)))
                if all(c%q==0 for c in f):
                    n[int(bool(u%p or v%p))] += 1
            strata.append((n[0],n[1]))
        assert strata == [(1,2*p-2),(p*p,(2*p-2)*p),
                          ((2*p-1)*p*p,(2*p-4)*p*p)]

        q = p**(2*r+3)
        for u,live in ((1,False),(2,True)):
            x = (-p*P*u*u,0,P*u,0)
            f = F(*x,p,r)
            assert all(c%(q//p)==0 for c in f)
            assert (not any(c%q for c in f))==live
            if not live:
                for j in range(4):
                    y = tuple(c+(q//p)*(i==j) for i,c in enumerate(x))
                    assert (F(*y,p,r)[-1]-f[-1])%q==0
        print("raw",p,r,[W*sum(row) for row in strata])

for p in (3,5):
    Z=[(u,v) for u,v in product(range(p),repeat=2) if u*v==0]
    W=lambda u,v: 2 if u==v==0 else 1
    for i,j in product(range(p-1), repeat=2):
        if i+j<=p-2:
            assert sum(W(u,v)*u**i*v**j for u,v in Z)%p==0
    assert sum(W(u,v)*(h(u)+h(v)) for u,v in Z)%p==8%p
    # Pointwise frame selector. At an off-axis-selected point, the image
    # line switches to e2 while the transformed carry becomes e1.
    for u,v in Z:
        picked=(1-pow((u+v-1)%p,p-1,p))%p
        H=(h(u)+h(v))%p
        frame_carry=(H*pow(4,-1,p)%p,0) if picked else (0,H)
        g=((u+v)%p,0)
        delta=tuple((a-b)%p for a,b in zip(frame_carry,g))
        assert delta==(0,0) if u==v==0 else delta[0 if picked else 1]==0
print("exact moment obstruction and moving-frame control passed")
