from pathlib import Path
import sys
from hashlib import sha256
from collections import Counter
from math import comb, factorial

base = Path(sys.argv[1]).resolve()
jj = int(sys.argv[2])
only = tuple(map(int,sys.argv[3].split(","))) if len(sys.argv)>3 else None
assert 0 <= jj < 11
b = (base/"thirteenth.py").read_bytes()
assert sha256(b).hexdigest() == (
    "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916"
)
sys.argv = ["thirteenth.py",*[str(base/f) for f in
    "twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py tenth.py eleventh.py base205".split()]]
s = b.decode().split("\nh12,h13=",1)[0]
for old,new in [
    ('"MOD = p**9"','"MOD = p**12"'),
    ('nodes((1,)+(2,)*5,12)','nodes((1,)+(2,)*5,15)'),
    ('raw(line(e[0]),e[1:],13)','raw(line(e[0]),e[1:],16)'),
    ('t%p**13 for t in h','t%p**16 for t in h'),
    ('len(C)==1386','len(C)==3432'),
    ('"range(1,7)"','"range(1,8)"'),
    ('t%p**9 for t in c','t%p**12 for t in c'),
    ('t%p**9 for t in f','t%p**12 for t in f'),
    ('items())%p**8','items())%p**11'),
    ('"%p**8 for j"','"%p**11 for j"'),
    ('raw(a,y,13)[0]','raw(a,y,16)[0]'),
    ('fact=(1,1,2,6,24)','fact=(1,1,2,6,24,120)'),
    ('(0,-6,11,-6,1))"','(0,-6,11,-6,1),(0,24,-50,35,-10,1))"'),
    ('"r.indices(5,4)"','"r.indices(5,5)"'),
    ('"8 if sum(a)==4 else 5 if sum(a)==3 else sum(a)"',
     '"11 if sum(a)==5 else 8 if sum(a)==4 else 5 if sum(a)==3 else sum(a)"'),
    ('groups=(2,) if mode=="--probe14" else (1,) if mode=="--thin" else (1,0)',
     'groups=(0,)'),
    ('for j in (range(1) if mode=="--probe14" else range(p)):','for j in (jj,):'),
    ('        n+=p**len(N1)\n        if "+" not in ctl:',
     '        n+=p**len(N1)\n'
     '        advance(14,Q,X,V,B,D,H,A,shifted,q,N1,chi,raw,F,a,ctl,ev)\n'
     '        if "+" not in ctl:'),
    ('                    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)',
     '                    visit(Q,B,v1,raw,F,a,ctl,H2,units,checked8)'),
]:
    assert old in s,old
    s = s.replace(old,new)

ledger16, terminal16, sharp = [], [], Counter()

def visit(Q,B,v,raw,F,a,ctl,H2,units,checked8):
    key = tuple(t%p for t in v)
    if only is not None and only != key:
        return
    ctl["n14"] = ctl["n15"] = ctl["n16"] = 0
    old12,old13 = ctl["n12"],ctl["n13"]
    start = len(terminal16)
    zero8(Q,B,v,raw,F,a,ctl,H2,units,checked8)
    ledger16.append((key,ctl["n12"]-old12,ctl["n13"]-old13,
                     ctl["n14"],ctl["n15"],ctl["n16"]))
    if ctl["n15"]:
        assert len(terminal16)-start == 22

def advance(e,Q,X,V,B,D,H,U,shift,q,N,chi,raw,F,a,ctl,ev):
    k = e-5
    d = len(N)+len(H.right)
    U = restrict(U,q,N)
    def project(P,m):
        return proj(proj(P,B.left,m),D.left,m)
    eta = solve(divide(project(ev(U,p**k),p**k),p**(k-1)),H)
    for j,w in enumerate(H.right):
        eta = tuple(add(f,{1<<(6*(len(N)+j)):c}) if c else f
                    for f,c in zip(eta,w))
    base = restrict(shift,q,N)
    moved = base[:chi]+plus(base[chi:],eta,p**(k-5))
    U = plus(plus(U,substitute(V,moved),1),substitute(V,base),-1)
    c = solve(divide(proj(ev(U,p**k),B.left,p**k),p**(k-1)),D)
    U = plus(U,proj(c,list(zip(*B.right))),p**(k-3))
    U = plus(U,solve(divide(ev(U,p**k),p**(k-1)),B),p**(k-2))

    def gate(packet):
        return unpack(proj(divide(project(packet,MOD),p**k),H.left,p),d)
    P = gate(ev(U,MOD))
    m = len(H.left)
    deg = max(map(sum,P),default=-1)
    assert deg < p
    z = (10,)*d
    f,x = raw(a,r.add(X,evalvec(U,z),p),16)
    assert all(t%p**(e-1)==0 for t in F(x,p**16))
    c = r.divide(tuple(t%p**e for t in f),p**(e-1))
    assert r.matvec(H.left,r.matvec(D.left,r.matvec(B.left,c))) == val(P,z,m)
    n = 0
    if e < 16:
        for t,K,*_ in blocks(lambda z:val(P,z,m),d,P,m):
            n += p**len(K)
            advance(e+1,Q,X,V,B,D,H,U,moved,t,K,chi,raw,F,a,ctl,ev)
    else:
        assert (B.rank,D.rank,H.rank,d,m,deg) == (0,0,2,15,4,1)
        J = r.Frame(r.jacobian(P,(0,)*d,m),d)
        c = val(P,(0,)*d,m)
        assert J.solve(r.negative(c)) is None
        terminal16.append((q,d,deg,n,p**23,tuple(sorted(P.items()))))
        if jj == 0 and only == (1,3,5,0,0):
            assert J.rank==2 and any(c[2:])
            assert all(not any(v[2:]) for a,v in P.items() if sum(a))
            # R_5 是 t -> R(tU) 的五阶差分除以 5!。
            S = tuple({} for _ in range(6))
            for t in range(6):
                L = ev(tuple({e:t*v%MOD for e,v in f.items() if t*v%MOD}
                             for f in U),MOD)
                S = plus(S,L,(-1)**(5-t)*comb(5,t)*pow(factorial(5),-1,MOD))
            E = gate(S)
            assert max(map(sum,E),default=-1)<=0
            C = tuple((x-y)%p for x,y in zip(c,val(E,(0,)*d,m)))
            sharp[(n,0 if J.solve(r.negative(C)) is None else p**(d-J.rank))]+=1
    ctl[f"n{e}"] += n*p**(25-3*B.rank-2*D.rank-H.rank)

exec(s)
assert len(ledger16)==len({row[0] for row in ledger16})==(121 if only is None else 1)
assert len(terminal16)==(242 if only is None else 22)
tot = tuple(sum(row[i] for row in ledger16) for i in range(1,6))
m = 34 if only is None else 33
assert tot == tuple(2*p**e for e in range(m,m+4))+(0,)
print("receipt",jj,raw(line(jj),O,2)[1],tot,
      r.digest(sorted(ledger16)),r.digest(terminal16),sharp)

if jj == 0:
    x = (
        1130172838738086,2,2480006242704485,3381936770601452,
        3641329702641763,1469569839423896,3795515377437003,4101642972815465,
        3834065213949710,3908965516360131,3911842588132165,3535735640310315,
        3113519751511358,224816522761302,2237685592172679,2440004631666602,
        2653637073628248,864226053998058,597981405520502,1340377419951590,
        821365047498742,3894539398361558,4090713879071633,2138188001278934,
        1515927736582908,1393612993515986,369367166594986,2528986633828052,
        100608804,536673383145950,10650662,36014,
    )
    a = (8,2,0,7)
    assert tuple(t%p**3 for t in x)==raw(a,(1,3,5,0,0),3)[1]
    f = F(x,p**16)
    assert len(f)==33 and all(t%p**15==0 for t in f)
    assert (f[28]//p**15,f[31]//p**15)==(2,6)
    for i in range(32):
        g = F(r.add(x,r.unit(32,i),p**15),p**16)
        assert (g[28],g[31])==(f[28],f[31])
    X = (45,25,5,0,0)
    values = [raw(a,r.add(X,r.unit(5,4),p*t),16)[0] for t in range(6)]
    diff = [sum((-1)**(5-t)*comb(5,t)*v[i] for t,v in enumerate(values))
            %p**16 for i in range(6)]
    assert all(t%p**15==0 for t in diff)
    assert tuple(t//p**15*pow(120,-1,p)%p for t in diff)==(7,0,6,0,0,0)
    if only == (1,3,5,0,0):
        assert sharp=={(0,0):20,(0,p**13):2}
    print("native control",r.digest(x),"p15 root, p16 children = 0")
