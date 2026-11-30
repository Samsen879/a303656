from pathlib import Path
src=Path(__file__).resolve().parent/"frozen-1257/source17.py"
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
    "polymul","comp","sha256","prod")})
def units(n):
    return [tuple(int(i==j) for i in range(n)) for j in range(n)]
def div(f,k):
    assert all(c%p**k==0 for c in f.values()),k
    return {e:c//p**k for e,c in f.items()}
d0,d1=(64,2,74,6,33),(7,0,4,9,0)
v=(2077813209072,230683475,43077910,8435562,421899648)
assert tuple(a%p**4 for a in v)==tuple(a%p**4 for a in A[1])
assert not any(c%p**16 for c in out(v,True)[2])
E=units(7);O=(0,)*7
subs=[{O:(t-w)//p,E[0]:p*u,E[1]:p*p*r,E[j+2]:p**3}
      for j,(t,w,u,r) in enumerate(zip(v,X,d0,d1))]
P=[comp({e:c[j] for e,c in C.items() if c[j]},subs,m) for j in range(6)]
rows=[P[0],polyadd((1,P[1]),(-6*p,P[0]),mod=m),*P[2:]]
def heads(q, pa, pb, t):
    head=[div(rows[0],9),div(rows[1],11)]
    R,S=[[h.get(e,0)%q for e in E[2:]] for h in head]
    nonlinear=[{e:c%q for e,c in h.items() if e not in E[2:] and e not in E[:2] and c%q}
               for h in head]
    assert all(c%p==0 for f in nonlinear for c in f.values())
    lin=[[h.get(e,0)%q for e in E[:2]] for h in head]
    det=pow(R[0]*S[4]-R[4]*S[0],-1,q)
    def solve(a,b):
        return [polyadd((det*S[4],a),(-det*R[4],b),mod=q),
                polyadd((-det*S[0],a),(det*R[0],b),mod=q)]
    f,g=[polyadd((-cl[0],pa),(-cl[1],pb),
                *[(-l[j],t[j-1]) for j in (1,2,3)],mod=q)
         for l,cl in zip((R,S),lin)]
    l,w=solve(f,g)
    z=[pa,pb,l,*t,w]
    for _ in range(4):
        l,w=solve(*[polyadd((1,r),(-1,comp(o,z,q)),mod=q) for r,o in zip((f,g),nonlinear)])
        z=[pa,pb,l,*t,w]
    assert all(not comp(f,z,q) for f in head)
    return z




def gate(z,level):
    return [div(comp(div(rows[j],w),z,p**(level-w)),level-1-w)
            for j,w in enumerate((14,15,16,16),2)]
I,J,a,b,c=({e:1} for e in units(5))
g=polyadd((7,I),(5,J),(1,a),(1,b),(2,c),mod=p)
assert comp(div(rows[2],14),heads(p,I,J,[a,b,c]),p)==polyadd((4,polymul(g,g,p)),mod=p)
t=[a,polyadd((-7,I),(-5,J),(-1,a),(-2,b),(p,c),mod=p**5),b]
Y=polyadd((8,J),(1,a),(8,b),(2,c),mod=p)
W=polyadd((1,I),(9,J),(-4,{(0,)*5:1}),mod=p)
expect=polyadd((1,polymul(Y,Y,p)),(2,polymul(W,W,p)),(4,W),mod=p)
assert gate(heads(p**5,I,J,t),17)==[expect,{},{},{}]

# G18 coefficients in order 1,J,D,a,b,J^2,k
table={
 (0,0):(2,8,4,10,4,0,0), (1,4):(3,0,8,2,2,5,5),
 (1,7):(6,10,8,5,3,6,6), (3,5):(2,8,5,1,3,9,9),
 (3,6):(1,1,5,2,7,2,2), (6,5):(9,4,6,9,4,9,9),
 (6,6):(9,9,6,10,8,2,2), (8,4):(6,3,3,6,8,5,5),
 (8,7):(5,9,3,9,9,6,6), (9,0):(8,3,7,1,7,0,0),
}
jj,dd,a0,b,l=({e:1} for e in units(5))
one={(0,)*5:1}
q=p**5
assert set(table)=={(w,y) for w in range(p) for y in range(p) if
                    (y*y+2*w*(w+2))%p==0}
for (w,y),co in table.items():
    A0,A1,A2,A3,A4,A5,A6=co
    ii=polyadd((w+4,one),(-9,jj),(p,dd),mod=q)
    preh=polyadd((6*y,one),(-6,a0),(-48,b),(-48,jj),(p,l),mod=q)
    pret=[a0,polyadd((-7,ii),(-5,jj),(-1,a0),(-2,b),(p,preh),mod=q),b]
    expect=polyadd(*zip(co,(one,jj,dd,a0,b,polymul(jj,jj,p),l)),mod=p)
    assert gate(heads(p**3,ii,jj,pret),18)==[expect,{},{},{}]
    if y:
        inv=pow(A6,-1,p)
        a=a0
        k=polyadd(*zip((-inv*A0,-inv*A1,-inv*A2,-inv*A3,-inv*A4,-inv*A5),
                         (one,jj,dd,a,b,polymul(jj,jj,q))),(p,l),mod=q)
    else:
        inv=pow(A3,-1,p)
        k=a0
        a=polyadd((-inv*A0,one),(-inv*A1,jj),(-inv*A2,dd),(-inv*A4,b),(p,l),mod=q)
    h=polyadd((6*y,one),(-6,a),(-48,b),(-48,jj),(p,k),mod=q)
    t=[a,polyadd((-7,ii),(-5,jj),(-1,a),(-2,b),(p,h),mod=q),b]
    z=heads(q,ii,jj,t)
    z4=heads(p**4,ii,jj,t)
    z3=heads(p**3,ii,jj,t)
    z2=heads(p**2,ii,jj,t)
    G=[]
    for j,r in enumerate((14,15,16,16),2):
        f=div(rows[j],r)
        S=comp(f,z,p**(19-r))
        assert S==comp(f,z4,p**(19-r))
        if j==3:
            assert (S==comp(f,z2,p**4))==(y==0)
            assert S==comp(f,z3,p**4)
        G.append(div(S,18-r))

    expected=(5+3*w*(w+2)+5*(w+1)*y)%p
    assert expected and G[1:]==[{(0,)*5:expected},{},{}]
    if (w,y)==(1,4):
        print("CONTROL_POLY",[(e,c) for e,c in G[0].items() if not any(e[:4])])
    print("G19",w,y,expected,flush=True)


def key(v):
    return tuple(t%p**4 for t in v)
K=[]
for I,J in product(range(p*p),range(p)):
    z=key(x+p*p*a*I+p**3*b*J for x,a,b in zip(v,d0,d1))
    w=(I+9*J-4)%p
    roots=tuple(y for y in range(p) if (y*y+2*w*(w+2))%p==0)
    K.append((z,w,roots))
keys={s[0] for s in K}
assert len(keys)==1331 and sum(bool(t) for z,w,t in K)==726
assert [i for i,c in enumerate(A) if key(c) in keys]==[1]
digest=sha256(repr(sorted(K)).encode()).hexdigest()
assert digest=="238807cb22c44ad4c2eddb68911aea76cad69b05c2da32b8d041bd79311d424b"
print("ZERO_KEYS",len(keys),sum(bool(t) for _,_,t in K),digest)
def valpoly(f,z,q):
    return sum(c*prod(a**b for a,b in zip(z,e)) for e,c in f.items())%q
def witness(I,J,z1,z2,z3):
    z=[I,J,0,z1,z2,z3,0]
    for e in range(10):
        f=valpoly(rows[0],z,m)
        g=valpoly(rows[1],z,m)
        r=-(f//p**(9+e))%p
        if e<8:
            s=-(g//p**(11+e))%p
            a,b=(8*r-10*s)*6%p,(5*s-6*r)*6%p
        else:
            a,b=9*r%p,0
        z[2]+=p**e*a
        z[6]+=p**e*b
    vv=tuple(x+p*p*a*I+p**3*b*J+p**4*t
             for x,a,b,t in zip(v,d0,d1,z[2:]))
    _,x,ff=out(vv,True)
    return vv,x,ff
for I,old,row,carry,z2 in [(5,18,29,10,3617),(0,16,28,5,0)]:
    vv,x,ff=witness(I,0,0,z2,0)
    assert key(vv)==key(x+p*p*a*I for x,a in zip(v,d0))
    q=p**(old+1)
    rr=tuple(c%q for c in ff)
    assert [(j,c) for j,c in enumerate(rr) if c]==[(row,carry*p**old)]
    cols=[tuple((a-b)%q//p**old for a,b in zip(original(
            x[:i]+(x[i]+p**old,)+x[i+1:],q),rr)) for i in range(32)]
    Frame=N["r"].Frame
    assert Frame(list(zip(*cols)),32).rank==27
    assert Frame(list(zip(*cols,[c//p**old for c in rr])),33).rank==28
    digest=sha256(repr(tuple(t%q for t in x)).encode()).hexdigest()
    assert digest=={5:"102fc3cde222ca2995cca4a934b0fbf4c4305abc2c87237a88722e9a7300754e",
                    0:"2b7617e39b72f4f364c5c707acf75603041e762b19cc5f5abf6d96b5d26d9904"}[I]
    print("RAW",I,old,row,carry,vv,key(vv),digest)
print("VERIFIED second zero chart shares the shifted p19 obstruction")
