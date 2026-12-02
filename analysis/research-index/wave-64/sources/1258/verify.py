from pathlib import Path
from sys import argv
src=Path(argv[1] if len(argv)>1 else "a303656-ordinary-coverage/source17.py").resolve()
code=src.read_text().split("entries=[literal_eval",1)[0]
for old,new in [
    ("motion_text=sys.stdin.read()","motion_text=''"),
    ("m=p**17","m=p**19"),("raw(alpha,v,17)","raw(alpha,v,19)"),
    ("range(6),repeat=5) if sum(e)<=5","range(7),repeat=5) if sum(e)<=6"),
    ("falling(k) for k in range(6)","falling(k) for k in range(7)"),
    ("len(C)==252","len(C)==462"),
    ("fb24e986d3cccf9cd18d4fc423d73a608c7a97fc3aa7502abb5037ba4253c716",
     "cd470f736bafa274245132e7004f54a6c077f4f8229b15ecd2a087edfb163854"),
]:
    assert code.count(old)==1
    code=code.replace(old,new)
env={"__file__":str(src)}
exec(compile(code,str(src),"exec"),env)
globals().update({n:env[n] for n in (
    "p","m","C","X","A","N","out","original","product","polyadd",
    "polymul","comp","sha256")})

def units(n):
    return [tuple(int(i==j) for i in range(n)) for j in range(n)]
def div(f,k):
    assert all(c%p**k==0 for c in f.values())
    return {e:c//p**k for e,c in f.items()}
def key(v):
    return tuple(t%p**4 for t in v)

d0,d1=(64,2,74,6,33),(7,0,4,9,0)
v=(1378216835134,389286931,72695256,14234982,439800993)
assert key(v)==key(A[0])
assert not any(c%p**16 for c in out(v,True)[2])
E=units(7)
subs=[{(0,)*7:(t-o)//p,E[0]:p*u,E[1]:p*p*w,E[j+2]:p**3}
      for j,(t,o,u,w) in enumerate(zip(v,X,d0,d1))]
P=[comp({e:c[j] for e,c in C.items() if c[j]},subs,m) for j in range(6)]
rows=[P[0],polyadd((1,P[1]),(-6*p,P[0]),mod=m),*P[2:]]
H=[div(rows[0],9),div(rows[1],11)]
weights=(14,15,16,16)

def heads(q,I,J,t):
    R,S=[[f.get(e,0)%q for e in E[2:]] for f in H]
    high=[{e:c%q for e,c in f.items() if e not in E and c%q} for f in H]
    assert all(c%p==0 for f in high for c in f.values())
    inv=pow(R[0]*S[4]-R[4]*S[0],-1,q)
    def solve(a,b):
        return (polyadd((inv*S[4],a),(-inv*R[4],b),mod=q),
                polyadd((-inv*S[0],a),(inv*R[0],b),mod=q))
    rhs=[polyadd((-f.get(E[0],0),I),(-f.get(E[1],0),J),
                 *[(-r[j],t[j-1]) for j in (1,2,3)],mod=q)
         for r,f in zip((R,S),H)]
    l,w=solve(*rhs)
    z=[I,J,l,*t,w]
    for _ in range(4):
        l,w=solve(*[polyadd((1,f),(-1,comp(g,z,q)),mod=q)
                    for f,g in zip(rhs,high)])
        z=[I,J,l,*t,w]
    assert all(not comp(f,z,q) for f in H)
    return z

def gate(z,level):
    return [div(comp(div(rows[j],w),z,p**(level-w)),level-1-w)
            for j,w in enumerate(weights,2)]

I,J,a,b,c=({e:1} for e in units(5))
g=polyadd((7,I),(5,J),(1,a),(1,b),(2,c),mod=p)
assert comp(div(rows[2],14),heads(p,I,J,[a,b,c]),p)==polyadd(
    (4,polymul(g,g,p)),mod=p)
t=[a,polyadd((-7,I),(-5,J),(-1,a),(-2,b),(p,c),mod=p**5),b]
Y=polyadd((2,I),(8,J),(1,a),(8,b),(2,c),mod=p)
W=polyadd((1,I),(9,J),mod=p)
assert gate(heads(p**5,I,J,t),17)==[
    polyadd((1,polymul(Y,Y,p)),(2,polymul(W,W,p)),(4,W),mod=p),
    {},{},{}]

# 模 p^18 原行28的系数顺序为 1,J,D,a,b,J^2,k。
table={
 (0,0):(3,8,4,10,4,0,0), (1,4):(7,0,8,2,2,5,5),
 (1,7):(9,10,8,5,3,6,6), (3,5):(6,8,5,1,3,9,9),
 (3,6):(3,1,5,2,7,2,2), (6,5):(8,4,6,9,4,9,9),
 (6,6):(9,9,6,10,8,2,2), (8,4):(6,3,3,6,8,5,5),
 (8,7):(3,9,3,9,9,6,6), (9,0):(4,3,7,1,7,0,0),
}
assert set(table)=={(w,y) for w in range(p) for y in range(p)
                    if (y*y+2*w*(w+2))%p==0}
J,D,u,b,l=({e:1} for e in units(5))
one={(0,)*5:1}
q=p**5
for (w,y),co in table.items():
    I=polyadd((w,one),(-9,J),(p,D),mod=q)
    J2=polymul(J,J,q)
    def section(a,k):
        h=polyadd((6*y,one),(-6,a),(-48,b),(-12,I),(-48,J),(p,k),mod=q)
        return [a,polyadd((-7,I),(-5,J),(-1,a),(-2,b),(p,h),mod=q),b]
    expected=polyadd(*zip(co,(one,J,D,u,b,J2,l)),mod=p)
    assert gate(heads(p**3,I,J,section(u,l)),18)==[expected,{},{},{}]
    if y:
        inv=pow(co[6],-1,p)
        a=u
        k=polyadd(*[(-inv*c,f) for c,f in zip(co,(one,J,D,a,b,J2))],
                  (p,l),mod=q)
    else:
        inv=pow(co[3],-1,p)
        k=u
        a=polyadd(*[(-inv*co[i],f) for i,f in zip((0,1,2,4),(one,J,D,b))],
                  (p,l),mod=q)
    t=section(a,k)
    z=heads(q,I,J,t)
    G=gate(z,19)
    assert G==gate(heads(p**4,I,J,t),19)
    veto=(5+3*w*(w+2)+5*(w+1)*y)%p
    assert veto and G[1:]==[{(0,)*5:veto},{},{}]
    f=div(rows[3],15)
    assert comp(f,z,p**4)==comp(f,heads(p**(3 if y else 2),I,J,t),p**4)

ledger=[]
for i,j in product(range(p*p),range(p)):
    z=key(t+p*p*a*i+p**3*b*j for t,a,b in zip(v,d0,d1))
    w=(i+9*j)%p
    ledger.append((z,w,tuple(y for y in range(p) if (y*y+2*w*(w+2))%p==0)))
keys={entry[0] for entry in ledger}
assert len(keys)==1331 and sum(bool(r) for _,_,r in ledger)==726
assert [i for i,t in enumerate(A) if key(t) in keys]==[0]
assert sha256(repr(sorted(ledger)).encode()).hexdigest()==(
    "4309f78a7b198f13e7cd49870d0c756c57bb4c554d920744c59784f1ed24a93e")

for i,old,row,carry,vv in [
    (1,18,29,10,(116568414300917,389287173,1900334,14235708,1328270761867)),
    (2,16,28,5,(333223148512844,389287415,68642966,14236434,2849467605891)),
]:
    assert key(vv)==key(t+p*p*a*i for t,a in zip(v,d0))
    _,x,ff=out(vv,True)
    q=p**(old+1)
    ff=tuple(c%q for c in ff)
    assert [(j,c) for j,c in enumerate(ff) if c]==[(row,carry*p**old)]
    cols=[tuple((a-b)%q//p**old for a,b in zip(original(
            x[:j]+(x[j]+p**old,)+x[j+1:],q),ff)) for j in range(32)]
    Frame=N["r"].Frame
    assert Frame(list(zip(*cols)),32).rank==27
    assert Frame(list(zip(*cols,[c//p**old for c in ff])),33).rank==28
    print("RAW",i,sha256(repr(tuple(t%q for t in x)).encode()).hexdigest())
