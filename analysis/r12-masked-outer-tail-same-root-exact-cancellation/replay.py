from fractions import Fraction as F
from math import gcd, isqrt

X, Z, J, B = 2**15, 512, 432, 220
assert Z**5 == X**3 and X*X > 4*Z**3
targets = range(X+1+(B-X-1)%J, 2*X+1, J)

def local(u):
    return u%7 != 0 or (u%49 == 0 and u%343 != 0)

def replay(s, t, hist):
    assert 0<s<t<X and s%16==t%16==8 and s%3==t%3==2
    h = (t-s)//4
    primes = [p for p in range(11,Z+1,4) if h%p and
              all(p%d for d in range(3,isqrt(p)+1,2))]
    tab = {1:(F(1),1,F(1),frozenset())}
    for p in primes:
        for d,(g,mu,A,S) in list(tab.items()):
            if d*p<=Z:
                tab[d*p] = (g*F(2,p-2),-mu,A*F(p,p-2),S|{p})
    def V(y):
        return sum(g for d,(g,*_) in tab.items() if d<=y)
    full = V(Z)
    lam = {d:mu*A*sum(g for e,(g,*_) in tab.items()
                      if d*e<=Z and gcd(d,e)==1)/full
           for d,(_,mu,A,_) in tab.items()}
    f = [F(8,7)-F(x,9) for x in hist]
    screened = [n for n in targets if local(n-s) and local(n-t)]
    mass = sum(f[n%7]**-2 for n in screened)

    inner, mods = 0, set()
    for d in tab:
        for e in tab:
            m = d*e//gcd(d,e)
            S = tab[d][3]|tab[e][3]
            if m<=2*X or len(S)<2:
                continue
            p,q = sorted(S)[-2:]
            if 2*p*q<=X:
                continue
            assert all((n-s)%(p*q) and (n-t)%(p*q) for n in targets)
            mods.add(m)
            inner += lam[d]*lam[e]*F(2**(len(S)-1),m)

    bulk = edge = 0
    for p in primes:
        for q in primes:
            if p>=q or 2*p*q<=X:
                continue
            common = F(4,(p-2)*(q-2))/full**2
            bulk += common*V(Z//q)
            if p*q<=2*X:
                edge += common*V(Z//p)*V(Z//q)
    assert bulk-edge == inner
    mixed = next((n,p,q) for n in screened for p in primes for q in primes
                 if p*q>2*X and (n-s)%p==0 and (n-t)%q==0)
    print(s,t,len(screened),len(mods),
          *[r*10**6//1 for r in (-mass*bulk,mass*edge,-mass*inner)],mixed)

replay(3**3+5**3,3**7+5**3,[0,2,2,1,2,1,1])
replay(7+1,7**5+1,[0,9,0,0,0,0,0])
gap7 = F(1,900)-F(3,11)*F(7,1800)
upper_I = F(8,6000)-F(16,120000)+F(388,18000000)
gap5 = F(147,440)*F(4,1500)*F(112,81)-upper_I
assert gap7>0 and gap5>0
print(gap7,gap5)

