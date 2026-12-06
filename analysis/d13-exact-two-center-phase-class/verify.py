q, d, rho = 4297, 169, 2233
def qr(a, p): return pow(a, (p-1)//2, p) == 1
def phase(u): return (1711*pow(u, -1, q) - 2512*u)**2 % q
def allowed(a): return all(qr(v, q) for v in (a, a-d, 69-a))

assert [allowed(a) for a in (249,418,587,756)] == [0,1,1,0]
assert 1603**2 % q == 3
for h in (319,-319,1706,-1706):
    assert (3*h**4 - 4*rho**2) % q == 0
    for s in (1603,-1603):
        a = h*(1+s)*pow(2,-1,q) % q
        assert not (qr(69-phase(a),q) and qr(69-phase(h-a),q))

A = {712,1011,3286,3585}
B0, B1 = {1572,1871}, {2426,2725}
assert {phase(u) for u in A} == {418}
assert {phase(u) for u in B0|B1} == {587}
L,U,D = 308551509340593416540081,315187328417021587407185,279072
p,l = 53,47
pp = p**3
def rd(u,c,k,v,m): return (c*u*u-(v-k*u*u)**2) % m
def crt(a,n,b,m): return a+n*((b-a)*pow(n,-1,m)%m),n*m

R = []
for u in range(1,pp):
    a = rd(u,91206,36086,93310,pp)
    if a%p**2 == 0 and qr(a//p**2,p) and qr(rd(u,103456,36086,93310,p),p):
        R.append(u)
S = [u for u in range(1,l) if all(qr(rd(u,c,45,29,l),l) for c in (13,1))]
assert (len(R),len(S)) == (104,8)
base = [crt(*crt(L,D,r,pp),s,l) for r in R for s in S]
rows = []
for h,T in ((860,B0),(-860,B1),(2583,B0),(-2583,B1)):
    assert {(h-u)%q for u in A} & (B0|B1) == T
    a,P = crt(*crt(*crt(0,pp,0,l),h,q),2*L,D)
    x = L+U-(L+U-a)%P
    classes = [crt(b,n,t,q)[0] for t in T for b,n in base]
    def count(lo,hi):
        return sum((hi-b)//P-(lo-1-b)//P for b in classes)
    rows.append(tuple(count(L,U)-count(max(L,X-U),min(U,X-L))
                      for X in (x,x+P)))
assert rows == [(936,739),(593,1045),(397,1246),(1132,538)]
assert sum(min(row) for row in rows[2:]) == 935
