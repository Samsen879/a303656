"""Independent literal translations, with planted characteristic-three cancellations."""
from fourth_lift import cubic_values, cubic_translation_pivots, fourth_lift
from itertools import product
from random import Random

def check_stabilizer(fun,p,d):
    cube=list(product(range(p),repeat=d))
    table={x:fun(x) for x in cube}
    f,terms,m=cubic_values(fun,d,p)
    pi=cubic_translation_pivots(terms,m,d,p)
    found=sum(all(table[x]==table[tuple((t+u)%p for t,u in zip(x,v))] for x in cube) for v in cube)
    assert found==p**(d-len(pi)),(found,pi,p,d)
    assert all(f(x)==table[x] for x in cube)
    return found

def cases():
    # Subtract the sole pure cube from a polynomial invariant in d=(1,1,1).
    # The reduced cubic shifts by -1 on d; adding a linear x restores it.
    def q3(x,restore):
        u,v,w=x
        return (((u-v)**2*(u-w)-u**3+restore*u)%3,)
    yield 3,3,lambda x:q3(x,0)
    yield 3,3,lambda x:q3(x,1)
    yield 3,4,lambda x:(((x[0]-x[1])**3+(x[2]+x[3])**2)%3, ((x[0]-x[1])*(x[2]+x[3]))%3)
    yield 5,4,lambda x:(((x[0]-x[1])**3+(x[2]+x[3])**2)%5, ((x[0]-x[1])*(x[2]+x[3]))%5)
    rng=Random(171)
    for p in (3,5,7):
        d=3
        al=[a for a in product(range(4),repeat=d) if sum(a)<=3]
        for trial in range(18):
            c=[(a,rng.randrange(p),rng.randrange(p)) for a in al]
            def f(x,c=c,p=p):
                y,z=0,0
                for a,c1,c2 in c:
                    v=1
                    for u,e in zip(x,a):v=(v*pow(u,e,p))%p
                    y+=v*c1;z+=v*c2
                return (y%p,z%p)
            yield p,d,f

if __name__=='__main__':
    got=[check_stabilizer(f,p,d) for p,d,f in cases()]
    assert got[:2]==[1,3],got[:2]
    print("PASS literal translations",len(got),got[:5])
