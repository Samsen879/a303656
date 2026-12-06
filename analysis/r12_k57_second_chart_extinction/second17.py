from pathlib import Path
from ast import literal_eval
import sys,json
args=sys.argv[1:]
log=sys.stdin.read()
src=Path(__file__).resolve().parent/"frozen-1257/source17.py"
code=src.read_text().split("entries=[literal_eval",1)[0]
env={"__file__":str(src)}
exec(compile(code.replace("motion_text=sys.stdin.read()","motion_text=''"),str(src),"exec"),env)
globals().update({n:env[n] for n in ("p","m","C","X","A","N","out","original",
                                   "product","polyadd","polymul","comp","sha256")})
entries=[literal_eval(s[5:]) for s in log.splitlines() if s.startswith("PACK ")]
assert len(entries)==len({q for q,_,_,_ in entries})==21
assert sum(s.startswith("SHEET ") for s in log.splitlines())==20
data=[(q,v) for q,ab,v,_ in entries if ab!=(7,4)]
for q,ab,v,rh in entries:
    _,coords=env["raw"](env["alpha"],v,16)
    assert N["r"].digest(coords)==rh and not any(original(coords,p**16))
d0=(64,2,74,6,33);d1=(7,0,4,9,0)
def units(n):
    return [tuple(int(i==j) for i in range(n)) for j in range(n)]
def div(f,k):
    assert all(c%p**k==0 for c in f.values())
    return {e:c//p**k for e,c in f.items()}
E=units(7);O=(0,)*7
E5=units(5);Z=(0,)*5
ii,jj,a,b,c=[{e:1} for e in E5]
z4=polyadd((6,ii),(10,jj),mod=p)
z0=polyadd((-1,a),(6,b),(3,c),(-2,z4),mod=p)
normal=[ii,jj,z0,a,b,c,z4]
g=polyadd((7,ii),(5,jj),(1,a),(1,b),(2,c),mod=p)
gg=polymul(g,g,p)
H=[{u:n%p for u,n in zip(E,(0,0,5,5,3,7,10)) if n},
   {u:n%p for u,n in zip(E,(2,7,6,6,8,4,8)) if n}]
led=[]
for q,v in data:
    assert not any(c%p**16 for c in out(v,True)[2])
    i,j,l=q
    al,be=(8*i+7*j+6*l)%p,(5*j+l)%p
    x,y=(al-7)%p,(5*(al-7)+3*(be-4))%p
    subs=[{O:(t-w)//p,E[0]:p*u,E[1]:p*p*r,E[j+2]:p**3}
          for j,(t,w,u,r) in enumerate(zip(v,X,d0,d1))]
    Q=[comp({e:c[j] for e,c in C.items() if c[j]},subs,m) for j in range(6)]
    assert all(c%p**16==0 for f in Q[4:] for c in f.values())
    rows=[Q[0],polyadd((1,Q[1]),(-6*p,Q[0]),mod=m),
          Q[2],polyadd((1,Q[3]),(-7*p,Q[2]),mod=m)]
    # The summed input contracts are the entire seven-variable coefficient polynomials.
    R=[{e:c%p for e,c in div(f,w).items() if c%p}
        for f,w in zip(rows,(9,11,14,16))]
    assert R[:2]==H,(q,R[:2])
    got=[comp(f,normal,p) for f in R[2:]]
    expect=[polyadd((4,gg),(8*x+6*y,g),mod=p),
            polyadd((6,gg),(9*x+3*y,g),(2*x*x+10*y*y,{Z:1}),mod=p)]
    if got!=expect:
        print("FAIL",q,x,y,got,expect)
        raise SystemExit(1)
    led.append((q,tuple(tuple(sorted(f.items())) for f in R)))
    print("PASS",q,x,y,flush=True)
h=sha256(repr(led).encode()).hexdigest()
assert h=="96a7138244e9d5f0793f0a9c2ec99688f67f19c95bebc7b600c98aad0f585ea2"
print("PARAMETER_SHA",h)


M={(i,j) for i in range(p*p) for j in range(p)}
def key(v):
    return tuple(t%p**4 for t in v)
def coset(v):
    return {key(t+p*p*a*i+p**3*b*j for t,a,b in zip(v,d0,d1)) for i,j in M}
def label(q):
    i,j,l=q
    al,be=(8*i+7*j+6*l)%p,(5*j+l)%p
    return (al-7)%p,(5*(al-7)+3*(be-4))%p
groups={}
cover=set()
for q,v in data:
    keys=coset(v)
    groups.setdefault(min(keys),[]).append((q,label(q)))
    cover|=keys
    xx,yy=label(q)
    assert min(keys)[1]==p*p*((4+6*(xx or 2*yy))%p)
print("GROUPS",sorted(groups.items()))
h=sha256(repr(sorted(cover)).encode()).hexdigest()
assert h=="53aa39f104be7e8003cd089f2717aa8fbdaf4b3a98cf444da3bc00716600896b"
print("ORDINARY_KEYS",len(cover),h)
old=[literal_eval(s[5:])[2] for s in (src.parent/"REPLAY.txt").read_text().splitlines()
     if s.startswith("PACK ")]
p1=set().union(*(coset(v) for v in old))
print("INTERSECT",len(cover&p1),[i for i,v in enumerate(A) if key(v) in cover])

assert len(data)==20 and len(groups)==10 and len(cover)==13310
for group in groups.values():
    (_, (x,z)), (_, (w,y))=sorted(group,key=lambda entry:entry[1],reverse=True)
    assert x and z==w==0 and y==6*x%p
assert not (cover&p1) and not cover&{key(v) for v in A}
own_corner=next(v for q,ab,v,_ in entries if ab==(7,4))
assert not cover&coset(own_corner)
assert [i for i,v in enumerate(A) if key(v) in coset(own_corner)]==[1]
assert len({((7*t+5*u+2*w+117*r)%p**2,(10*t+5*u+2*w+8*r)%p)
            for t in range(2*p-1) for u,w,r in product(range(p),repeat=3)})==p**3
for g,r,vv,digest in [
 (0,8,(4741612691669,71425574,13390802,20841934,18533600607),
  "4d20f71d41e258b16440a36e2247d8423771a0c6e0fd7a15d22ee2ee9a1bf379"),
 (7,10,(5213652601670,71425574,13390802,20812652,20555918014),
  "c8f33754e9408904751f8d9feb92a294afbd57620aaa42ff85b04050c4f5356e"),
]:
    assert key(vv)==(12503,6776,8928,7791,12578) and key(vv) in cover
    _,coords,ff=out(vv,True)
    assert [(j,c) for j,c in enumerate(ff) if c]==[(29,r*p**16)]
    cols=[tuple((a-b)%m//p**16 for a,b in zip(
        original(coords[:i]+(coords[i]+p**16,)+coords[i+1:],m),ff))
          for i in range(32)]
    Frame=N["r"].Frame
    assert (Frame(list(zip(*cols)),32).rank,
            Frame(list(zip(*cols,[c//p**16 for c in ff])),33).rank)==(27,28)
    assert sha256(repr(coords).encode()).hexdigest()==digest
    print("RAW_CONTROL",g,r,digest)
if args:
    assert len(args)==1
    Path(args[0]).write_text(json.dumps(sorted(cover),separators=(",",":"))+"\n")

