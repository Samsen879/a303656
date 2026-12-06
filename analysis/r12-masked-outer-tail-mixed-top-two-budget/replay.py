from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod

X, Z, J = 2**15, 512, 432

def replay(s, t, B, hist):
    assert 0 < s < t < X
    assert (B-s)%16 == (B-t)%16 == 4
    h = (t-s)//4
    primes = [p for p in range(11,Z+1,4) if h%p and
              all(p%d for d in range(3,isqrt(p)+1,2))]
    tab = {1:(F(1),1,F(1),frozenset())}
    for p in primes:
        for d,(g,mu,A,S) in list(tab.items()):
            if d*p <= Z:
                tab[d*p] = (g*F(2,p-2),-mu,A*F(p,p-2),S|{p})

    def V(y):
        return sum(g for d,(g,*_) in tab.items() if d<=y)
    full = V(Z)
    lam = {d:mu*A*sum(g for e,(g,*_) in tab.items()
                      if d*e<=Z and gcd(d,e)==1)/full
           for d,(_,mu,A,_) in tab.items()}

    def local(u):
        return u%7!=0 or (u%49==0 and u%343!=0)
    def w(n):
        return (F(8,7)-F(hist[n%7],9))**-2
    N = [n for n in range(X+1+(B-X-1)%J,2*X+1,J)
         if local(n-s) and local(n-t)]
    P = sum(map(w,N))

    W, core = Counter(), {}
    for d in tab:
        for e in tab:
            m = d*e//gcd(d,e)
            S = tab[d][3]|tab[e][3]
            if m<=2*X or len(S)<2:
                continue
            p,q = sorted(S)[-2:]
            if 2*p*q<=X:
                continue
            W[m] += lam[d]*lam[e]
            core[m] = p,q,S-{p,q}

    def split(n,p,q):
        return ((n-s)%p==0 and (n-t)%q==0 or
                (n-t)%p==0 and (n-s)%q==0)
    def direct(n,p,q,C):
        return split(n,p,q) and all((n-s)*(n-t)%r==0 for r in C)

    events = [(n,m) for m in W for n in N if direct(n,*core[m])]
    hit = sum(w(n)*W[m] for n,m in events)
    ground = P*sum(v*F(2**(1+len(core[m][2])),m) for m,v in W.items())

    def amplitude(y,n):
        return sum(g*prod(1-F(r,2) for r in S if (n-s)*(n-t)%r==0)
                   for d,(g,_,_,S) in tab.items() if d<=y)
    complete = removed = ground2 = 0
    for p in primes:
        for q in primes:
            if p>=q or 2*p*q<=X:
                continue
            A = 2*F(p,p-2)*F(q,q-2)/full**2
            y,z = Z//p,Z//q
            edge = V(y)*V(z) if p*q<=2*X else 0
            ground2 += 2*P*A*(V(z)-edge)/(p*q)
            for n in N:
                if split(n,p,q):
                    complete += w(n)*A*amplitude(y,n)*amplitude(z,n)
                    removed += w(n)*A*edge
    assert hit==complete-removed and ground==ground2
    assert bool(events)==(s!=176)
    print(B,s,t,len(N),len(W),len(events),
          *[v*10**6//1 for v in (complete,removed,hit,ground,hit-ground)],
          min(events) if events else None)

replay(152,2312,220,[0,2,2,1,2,1,1])
replay(368,19808,4,[0,2,2,1,2,1,1])
replay(8,16808,220,[0,9,0,0,0,0,0])
replay(176,16976,4,[0,9,0,0,0,0,0])

def log_upper(x, terms):
    return sum((-1)**(j-1)*x**j/j for j in range(1,terms+1))
assert log_upper(F(1,2),7)<F(203,500)
assert log_upper(F(1,5),3)<F(183,1000)
a = F(3,5)*F(203,500)-F(1,5)
b = F(3,5)*F(183,1000)-F(1,10)
k2 = 8*a*b/F(3,5)**4
assert k2==F(5341,202500)<F(1,36)
print(k2)

