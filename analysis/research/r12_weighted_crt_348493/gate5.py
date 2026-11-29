"""Exact maximum four-row union on the q=5 block (literal residues)."""
from functools import lru_cache

@lru_cache(None)
def gate(c,d):
    ps=(11,151,251,2251)
    order=((5,5),(25,25),(125,25),(125,125))
    X=Y=125
    n=X*Y
    families=[]
    for p,(a,b) in zip(ps,order):
        assert pow(3,2*a,p)==pow(5,18*b,p)==1
        U=[pow(3,c+2*x,p) for x in range(a)]
        V=[pow(5,d+18*y,p) for y in range(b)]
        assert (len(set(U)),len(set(V)))==(a,b)
        masks=[0]*p
        for x in range(X):
            for y in range(Y):
                masks[(U[x%a]+V[y%b])%p]|=1<<(x*Y+y)
        families.append(sorted(((m.bit_count(),j,m) for j,m in enumerate(masks)),reverse=True))
    loose=sum(f[0][0] for f in families)
    tails=[sum(f[0][0] for f in families[j:]) for j in range(5)]
    best,targets=0,None
    def search(j,m,ts):
        nonlocal best,targets
        u=m.bit_count()
        if j==4:
            if u>best or u==best and ts<targets:
                best,targets=u,ts
            return
        for s,t,v in families[j]:
            if u+s+tails[j+1]<best:
                break
            candidate=m|v
            if candidate.bit_count()+tails[j+1]>=best:
                search(j+1,candidate,ts+(t,))
    search(0,0,())
    return n,loose,best,targets
if __name__=='__main__':
    for p in ((1,0),(1,3),(1,6)):
        print(p,gate(*p),flush=True)
