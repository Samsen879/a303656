from base64 import b64decode
from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path
from tempfile import TemporaryDirectory
from sys import argv

def get(commit,path,pin=None):
    raw=(Path(argv[1])/Path(path).name).read_bytes()
    assert pin is None or sha256(raw).hexdigest()==pin
    return raw

rec=loads(get("4199cd6cf05ed0efc8c2db3f6cd053f22441fce0",
    "d13-j1-joined-floor-square/receipt.json",
    "a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8"))
stock=loads(get("b3504c69eaf7798572dece790247bc54cc5cc339",
    "d13-j10-sign17-whole-window/evidence/stocks.json",
    "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"))
st,owner,L,U,D=rec["unclosed_state_one_arms"][0]
assert (rec["j"],rec["partial_key"],st,owner)==(1,[443713,17],1,[31])
M={o:int(h,16) for o,h in stock}[31]

head="3db32ad09d58e2e614478c3efa588c4c4805144e"
fdir="lean-q6c-native-f34-signed-control/"
env={"__name__":"archive"}
exec(get(head,fdir+"export_f34.py",
    "3965667194f922206c97f245b5338e2e43464c362c1ed0625513d0859519b12e"),env)
receipt=loads(get(head,fdir+"upstream-3337-receipt.json",env["RECEIPT_DIGEST"]))
data=loads(get("34e9a45740dab59c18303239e30d568f2b555aa5",
    "d13-true-qp3-f20-fixed-u-closure/pinned-parent.json",
    "5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c"))
with TemporaryDirectory() as tmp:
    path=Path(tmp)/"archive.zip"
    path.write_bytes(b64decode("".join(data["base64"]),validate=True))
    f=env["compute"](env["fields"](path),receipt)

E=443713*rec["denominator"]
Q,rem=divmod(f["N"],E)
assert rem==0 and Q%M==0 and gcd(Q//M,M)==1
EL,EU=rec["height"]
assert E*(L-D)<EL<=E*L<=E*U<=EU<E*(U+D) and E*L%32==17
S=f["sigma"]
C,K,V=S+52*f["A"],13*f["F"]*f["G"]*E,f["g"]*Q
p,l,q=53,47,4297
rho=V*pow(K,-1,q)%q
assert (S%q,C%q,K%q,V%q,rho)==(169,69,2512,1711,2233)

def unit(x,m):return pow(x,(m-1)//2,m)==1
def phase(u):return ((V%q)*pow(u,-1,q)-(K%q)*u)**2%q
def P(u,c,m):
    u%=m
    return ((c%m)*u*u-((V%m)-(K%m)*u*u)**2)%m
def physical(u):
    t=V-K*u*u
    return (L<=u<=U and (u-L)%D==0 and t>0
            and (S-f["L0"]**2)*u*u<=t*t<=(S-f["L1"]**2)*u*u
            and f["t0"]*u<=V<=f["t1"]*u
            and f["V0"]*u<=V+K*u*u<=f["V1"]*u)

assert physical(L) and physical(U)
hs=(319,1706,-319,-1706)
assert len({h%q for h in hs})==4
assert all((3*h**4-4*rho*rho)%q==0 for h in hs)
assert 1603**2%q==3
bad=set()
for h in hs:
    for s in (1603,-1603):
        a=h*(s-1)*pow(2,-1,q)%q
        x,y=phase(a),phase(a+h)
        bad.add(tuple(sorted((x,y))))
        assert not (unit(C-x,q) and unit(C-y,q))
assert bad=={(1563,1732),(2734,2903)}

A={712,1011,3286,3585}
B={1572,1871,2426,2725}
assert {phase(u) for u in A}=={418} and {phase(u) for u in B}=={587}
assert [pow(t,12,q) for t in (418,587)]==[1075,1244]
assert all(unit(c-t,q) for t in (418,587) for c in (S,C))
assert all(T=={-u%q for u in T} for T in (A,B))

def crt(a,d,b,m):return a+d*((b-a)*pow(d,-1,m)%m),d*m
H=p**3*l*q
period=D*H
def center(h):
    a,m=crt(0,H//q,h,q)
    a,m=crt(a,m,2*L,D)
    return a+m*((L+U+m//2-a)//m)

xp,xm=center(860),center(-860)
assert (xp,xm)==(623738841342784150094242,623738834603920164543874)
assert gcd(xp,M)==gcd(xm,M)==1
R53=[u for u in range(1,p**3) if P(u,C,p**3)%p**2==0
     and unit(P(u,C,p**3)//p**2,p) and unit(P(u,S,p),p)]
R47=[u for u in range(1,l) if unit(P(u,C,l),l) and unit(P(u,S,l),l)]
assert (len(R53),len(R47))==(104,8)
bases=[crt(*crt(L,D,r,p**3),s,l) for r in R53 for s in R47]

def amount(labels,lo,hi):
    return sum((hi-u)//period-(lo-1-u)//period
               for a,d in bases for b in labels for u,_ in [crt(a,d,b,q)])

rows=[]
for h,X in ((860,xp),(-860,xm)):
    a={u for u in A if (h-u)%q in B}
    b={(h-u)%q for u in a}
    lo,hi=max(L,X-U),min(U,X-L)
    k=amount(a,lo,hi)
    assert len(a)==len(b)==2 and k==amount(b,lo,hi)
    rows.append((k,amount(a,L,U)-k,amount(b,L,U)-k))
assert rows==[(1315953450,728,739),(1315953591,619,593)]

good,miss=308553166699414361967761,308744816819933303586449
u=[good,xp-good,miss,xp-miss]
assert [phase(x) for x in u]==[418,587,418,801]
for x in u:
    assert physical(x) and x%p**3 in R53 and x%l in R47
    assert all(unit(P(x,c,t),t) for c in (S,C) for t in (7,11,17,19,29,41,q))
    assert gcd(x,M)==1 and f["N"]%(E*x)!=0
print(rows)
