from collections import Counter
from itertools import product

def control():
    def f(p,x,y):
        return (pow(3,1+2*x,p)+pow(5,6+18*y,p))%p
    Q=(11,151,251,2251)
    targets=(6,0,139,145)
    g=Counter(x%5 for x,y in product(range(125),repeat=2)
              if all(f(p,x,y)!=t for p,t in zip(Q,targets)))
    assert tuple(g[i] for i in range(5))==(2355,2364,2352,2984,2999)
    def cap(t):
        D={1:2,5:3,8:3}
        U,V,W=(Counter() for _ in range(3))
        for x,y in product(range(405),range(3)):
            k=D.get(x%9,0)*g[x%5]
            if k and (t is None or f(163,x,y)!=t):
                u,v=f(31,x,y),f(271,x,y)
                U[u]+=k
                V[v]+=k
                W[u,v]+=k
        return max((U[u]+V[v]-W[u,v],u,v)
                   for u,v in product(range(31),range(271)))
    a,b=cap(None),cap(19)
    print('native caps raw periods',a,b)
    assert a[0]==699066 and b[0]==681162
    n=15421407121388153
    assert tuple(n%p for p in (7,19,11,151,251,2251,163,31,271))==(
        4,3,6,0,139,145,19,23,168)
    assert [x for x in range(9)
            if f(7,x,0)!=n%7 and f(19,x,0)!=n%19 and x!=7]==[1,4,5,8]
    return a,b

if __name__=='__main__':
    control()

