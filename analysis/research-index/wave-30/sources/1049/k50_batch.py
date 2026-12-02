# k50_batch.py
from pathlib import Path
from hashlib import sha256
import sys

source, stack = sys.argv[1:]
f = Path(source).read_bytes()
assert sha256(f).hexdigest() == (
    "4c97e34f8507470e51d4851e471d414dd5ed0307e58105ece6cf78b91ae0b606")
s = f.decode()

def span(a,b,new):
    global s
    i = s.index(a)
    j = s.index(b,i)
    s = s[:i]+new+s[j:]

reader = r'''
CACHE={}
def schur(a,X,raw,F):
    env=dict(zip(raw.__code__.co_freevars,
                 (c.cell_contents for c in raw.__closure__)))
    pi,fc,rs,ts=(env[k] for k in ("pi","fc","rs","out"))
    assert len(pi)==len(rs)==27 and ts==(14,15,28,29,30,31)
    _,x=raw(a,X,14)
    d=p**3
    f=F(x,d*d)
    J=list(zip(*(tuple((w-b)%(d*d)//d for w,b in
         zip(F(r.add(x,r.unit(32,j),d),d*d),f)) for j in range(32))))
    A=[[J[j][k] for k in pi]+[int(i==t) for t in range(27)]
       for i,j in enumerate(rs)]
    for j in range(27):
        k=next(k for k in range(j,27) if A[k][j]%p)
        A[j],A[k]=A[k],A[j]
        u=pow(A[j][j],-1,d)
        A[j]=[t*u%d for t in A[j]]
        for i in range(27):
            if i!=j:
                u=A[i][j]
                A[i]=[(t-u*z)%d for t,z in zip(A[i],A[j])]
    Ai=[row[27:] for row in A]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    C=[[dot([J[j][k] for k in pi],col)%d for col in zip(*Ai)] for j in ts]
    E=[[(J[j][k]-dot(c,[J[t][k] for t in rs]))%d for k in fc]
       for j,c in zip(ts,C)]
    assert not any(v for row in E for v in row)
    i=X[0]%p
    rows=({12:242,13:(374-484*i)%d},{13:363},
          {26:363,27:(506+363*i)%d},{27:847},{},{})
    assert tuple({j:v for j,v in zip(rs,row) if v} for row in C)==rows
    return x,pi,fc,rs,ts,Ai,rows

def cache14(a,X,Q,raw,F):
    if CACHE:
        assert CACHE["X"]==X
        return CACHE["ev"]
    centers=((143,84,13,2,5),(551,292,53,10,5),(398,214,38,7,5),
             (245,136,23,4,5),(92,58,8,1,5),(500,266,48,9,5),
             (347,188,33,6,5),(194,110,18,3,5),(449,240,43,8,5),
             (296,162,28,5,5))
    assert X==centers[0]
    data=[schur(a,Y,raw,F) for Y in centers]
    print("SCHUR",len(data),flush=True)
    x,pi,fc,rs,ts,Ai,rows=data[0]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    samples=[]
    def at(v):
        M=p**14
        y=[b%p**3 for b in x]
        for k,u,w in zip(fc,v,X):
            y[k]=(x[k]+p*p*(u-w))%p**11
        for e,b in ((3,6),(6,9),(9,11)):
            f=F(y,p**b)
            rr=[f[j] for j in rs]
            assert not any(u%p**e for u in rr)
            rr=[u//p**e for u in rr]
            for k,row in zip(pi,Ai):
                y[k]+=p**e*(-dot(row,rr)%p**(b-e))
        f=F(y,M)
        assert not any(f[j]%p**11 for j in rs)
        w=tuple((f[j]-sum(k*f[t] for t,k in row.items()))%M
                for j,row in zip(ts,rows))
        assert not any(z%p**4 for z in w)
        out=tuple(z//p**4 for z in w)
        assert tuple(z%p**9 for z in out)==Q(v)
        if v==X or v==r.add(X,(2,0,0,0,0),p):
            assert raw(a,v,14)[0]==w
        samples.append((tuple(v),out))
        return out
    ev=taylor(at,X)
    assert len(samples)==len({v for v,w in samples})==126
    assert r.digest(samples)=="997a5841c1a9f1c3395cdff0208bb5bf83685da8822351afa4b2bdde2715b1a5"
    CACHE.update(X=X,ev=ev)
    print("CACHE14",len(samples),r.digest(samples),flush=True)
    return ev

'''
mask = r'''    if len(parts)!=11:return
    ev=cache14(a,X,sys._getframe(1).f_locals['Q'],raw,F)
    assert anc[0]==(143,84,13,2,5) and anc[-1]!=(38,0,7,0,0,0,0)
    assert (B.rank,D.rank,H.rank,len(H.right))==(0,1,0,4)
    assert len(D.pivots)==1
    h=r.digest(tuple(sorted(P.items())))
    signature=(B.rank,D.rank,H.rank,d,max(map(sum,P)),len(parts))
    n=sum(p**len(N) for _,N,*_ in parts)
    assert n==p**10
    led13.append((anc,q0,h,signature,n,p**23))
'''
gate = r'''        assert m==13
        degree=tuple(max((sum(e) for e,c in G.items() if c[j]),default=-1)
                     for j in range(5))
        assert degree==(2,1,-1,-1,-1)
        z=(0,)*m
        quad={e:(c[0],) for e,c in G.items() if sum(e)==2 and c[0]}
        Hess=[r.jacobian(quad,r.unit(m,j),1)[0] for j in range(m)]
        J=r.jacobian(G,z,5)
        A=r.Frame([J[1],*Hess],m)
        direction=next(v for v in A.right if r.dot(J[0],v)%p)
        c1=val(G,z,5)[1]
        y=r.Frame([J[1]],m).solve((-c1%p,))
        assert y is not None
        k=-val(G,y,5)[0]*pow(r.dot(J[0],direction)%p,-1,p)%p
        t0=r.add(y,direction,k)
        assert not any(val(G,t0,5))
        n=p**(m-2)
'''
receipt = r'''    row=(anc,q0,h,signature,tuple(sorted(Counter(b[-1] for b in bundle).items())),
         sum(t[-1] for t in bundle),r.digest(sorted(bundle)))
    led14.append(row)
    print("C14",row,flush=True)
'''

span("    ('nodes((1,)+(2,)*5,12)", "    ('items())%p**8", "")
s = s.replace("s=s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')\n", "")
i = s.index("def inspect13(")
s = s[:i]+reader+s[i:]
span("    if anc[-1]!=", "    assert all(sum(", mask)
span("        def g(e,j):", "        for positive in", gate)
s = s.replace("        for positive in (False,True):",
              "        for positive in (False,True):\n            t=t0")
span("    row=(q0,h", "\nsys.argv=", receipt)
s = s[:s.index("\npatch('exec(mid)'")]+"\nexec(s)\n"
sys.argv = [source, stack]
env = {}
exec(compile(s,"<K5(0) m9>", "exec"),env)
p, r = 11, env["r"]
lo, hi = env["led13"], env["led14"]
assert len(hi)==len({(a,q) for a,q,*_ in hi})==33
assert len({a for a,*_ in hi})==3
assert all(row[-2]==p**12 for row in hi)
assert sum(row[-2] for row in hi)*p**23==3*p**36
assert r.digest(sorted(lo))=="9950e3694d543889da03cc34198ad9863831112613ddb538acdf65b8f0322ccf"
assert r.digest(sorted(hi))=="a4514ec08a1da382a80f71ed1ecaadad6a864ccda0d11d1c4450222f8609b528"
print("TOTAL",len(hi),3*p**36,r.digest(sorted(hi)),r.digest(sorted(lo)))
