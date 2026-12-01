from pathlib import Path
import sys

_link_argv = sys.argv
sys.argv = ["repair.py","controls"]
exec(Path("repair.py").read_text().split('\nif mode=="controls":',1)[0])
sys.argv = _link_argv

X,aa,dd,ff,bb,tr = evaluate(0,2360,386318,30904984583)
ss,tt = A//aa,S//dd
assert (X%2**32,ff,bb)==(1038281819,(73,1181,5501,53,P0),(19,))
assert val(A,19)==2 and val(aa,19)==val(ss,19)==1
assert ((dd*dd+tt*tt)%29,(dd*dd+tt*tt)%19)==(4,5)

def traces(P,p):
    assert P%p
    zz = {i*i%p for i in range(1,p)}
    return {(z+pow(P,2,p)*pow(z,-1,p))%p for z in zz}

Ls29 = traces(A,29)
assert Ls29=={0,1,4,11,18,25,28}
assert {r for r in traces(S,29)
        if any((v-r)%29 in Ls29 for v in (-2,2))}=={2,3,26,27}
assert {r for r in traces(S,19)
        if all(((r*10)**2-pow(3,e,19))%19 for e in E)}=={6,8,10}

def cuts_for(n):
    es = [(q,e) for q,e in active[:n] if q!=19]
    hh = es[::2],es[1::2]
    G = prod(q**e for q,e in es)
    k = aa//gcd(aa,G)
    k //= gcd(k,P0*P1)
    assert val(k,19)==1
    return hh,G,[k*j for j in (1,P0,P1,P0*P1)]

mode = sys.argv[1]
if mode=="control":
    hh,G,ks = cuts_for(22)
    a2 = ks[0]*product_at(hh[0],22)*product_at(hh[1],623)
    d2 = seed(right,34349385762)
    s2,t2 = A//a2,S//d2
    assert a2*s2==A and d2*t2==S and (s2-a2)%2==(t2-d2)%2==0
    assert a2 not in (aa,ss) and d2 not in (dd,tt)
    x,y = (s2-a2)//2,(t2-d2)//2
    u = B+2*(x*x+y*y)
    assert 2*u==a2*a2+s2*s2+d2*d2+t2*t2
    assert B<u<=V and (u%64,u%3,u%2**32)==(27,2,809432987)
    assert 10000*(25+u*u)//(25+B*B)==10781
    assert sum(q*q for q in twice_mul(x,y,x+a2,y+d2))==u*u-B*B
    assert sum(q*q for q in twice_mul(x+a2,y,x,y+d2))==u*u-C*C
    pp = tuple(p for j,p in enumerate(F,1) if row(u,j,p))
    assert pp==(73,29,53,P0)
    assert all((u*u-pow(3,e,p))%p for p in I for e in E)
    assert ((d2*d2+t2*t2)%29,(d2*d2+t2*t2)%19)==(27,10)
    assert (a2*a2+s2*s2)%P0==280223
    print(u%2**32,tuple(u%(p*p) for p in pp))
    raise SystemExit

ALL = 384*19*prod(F)
plus = plus_records()
assert len(plus)==435899
if mode=="lock":
    L = (aa*aa+ss*ss)%P0
    assert L==371900
    dc = [c for c,R in plus.items() if (L+R)%P0 in (2,P0-2)]
    assert sorted(dc)==[30904984583,40223071224]
    assert {seed(right,c) for c in dc}=={dd,tt}
    assert {(plus[c]%29,plus[c]%19) for c in dc}=={(4,5)}
    print("locked",dc)
    raise SystemExit

assert mode=="full"
want = {73,1181,5501,53,P0,29}
mods = (P0,5501,1181,73,29)
M = 384*prod(mods)
keys,m = [310],384
for p in mods:
    keys,m = crt(keys,m,[-2,2],p)
assert m==M and len(keys)==32 and 2*M<2**64

def support(p):
    if A%p:
        return traces(A,p)
    assert A%(p*p)
    return {i*i%p for i in range(1,p)}

small = {p:support(p) for p in want if p!=P0}
assert A%P0==0 and A%(P0*P0)
def can(R,p):
    if p!=P0:
        return any((sig-R)%p in small[p] for sig in (-2,2))
    return any(pow((sig-R)%p,(p-1)//2,p)==1 for sig in (-2,2))

count = prod(e+1 for _,e in right[0])*(N+1)
assert right[1]==1 and prod(q**e for q,e in right[0])==S//C
stage = [0,0,0,0]
unique = {}
for dc,R in plus.items():
    if not can(R,29):
        continue
    stage[0]+=1
    if R%19 not in (6,8,10):
        continue
    stage[1]+=1
    if not all(can(R,p) for p in want-{29,P0}):
        continue
    stage[2]+=1
    if not can(R,P0):
        continue
    stage[3]+=1
    dc=min(dc,count-1-dc)
    assert dc not in unique or unique[dc]==R
    unique[dc]=R
assert stage==[186825,124995,33875,33875] and len(unique)==16938
print("plus",stage,len(unique),flush=True)

assert (19,2) in active[:38]
hh,G,ks = cuts_for(38)
bot,top = window(A,S)
lines = [f"{M} {len(unique)} {len(keys)}"," ".join(map(str,keys))]
lines.extend(f"{R%M} {dc}" for dc,R in unique.items())
for side in hh:
    lines.append(str(len(side)))
    for q,e in reversed(side):
        lo,hi=logs(q)
        lines.append(f"{e} {pow(q,2,M)} {lo} {hi}")
lines.append("4")
for k in ks:
    j,rem=divmod(A,k*G)
    assert not rem and val(k,2)==1 and k%3 and val(j,19)==1
    lo,hi=logs(ceil(bot,k))[0],logs(top//k)[1]
    lines.append(f"{pow(k,2,M)} {pow(j,2,M)} {lo} {hi}")

cp = run(["./fold"],input="\n".join(lines)+"\n",capture_output=True,
         text=True,check=True)
stats = [tuple(map(int,line.split())) for line in cp.stderr.splitlines()]
assert stats==[(0,402849610,0),(1,422947458,0),
               (2,425255826,0),(3,441833934,0)]
assert not cp.stdout.strip()
print("join",stats)
