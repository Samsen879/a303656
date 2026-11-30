# k51.py
from pathlib import Path
import base64, json, sys, zlib

prior, ancestor, stack = sys.argv[1:4]
g = int(sys.argv[4]) if len(sys.argv)>4 else -1
assert -1<=g<6
src = Path(prior).read_text()
end = src.index("\nspan(\"    ('nodes((1,)+(2,)*5,12)\"")
sys.argv = [prior,ancestor,stack]
old = {}
exec(compile(src[:end],prior,"exec"),old)
s = old["s"]
reader = old.get("reader",old.get("cut_code"))

def patch(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b,1)

def span(a,b,new):
    global s
    i=s.index(a)
    j=s.index(b,i)
    s=s[:i]+new+s[j:]

a=reader.index("    centers=")
try:
    b=reader.index("\n    d=p**3",a)
except ValueError:
    b=reader.index("\n    dot=lambda",a)
reader=reader[:a]+"""    assert X==(551,292,53,10,5)
    x,pi,fc,rs,ts,Ai,rows=schur(a,X,raw,F)"""+reader[b:]
reader=reader.replace(
    "997a5841c1a9f1c3395cdff0208bb5bf83685da8822351afa4b2bdde2715b1a5",
    "88412b15ec84c54fba1af2cd5cb30bbfd5743be353d748fd62a553f60a2f3f28")

mask=r'''    if len(parts)==121:
        group=anc[-1][0]%4
    elif len(parts)==11:
        group=4
    elif len(parts)==1331:
        group=5
    else:
        raise AssertionError((anc,q0,len(parts)))
    if GROUP>=0 and group!=GROUP:return
    assert anc[0]==(551,292,53,10,5)
    ev=cache14(a,X,sys._getframe(1).f_locals['Q'],raw,F)
    assert (B.rank,D.rank,H.rank,len(H.right))==(0,1,0,4)
    assert len(D.pivots)==1
    h=r.digest(tuple(sorted(P.items())))
    signature=(B.rank,D.rank,H.rank,d,max(map(sum,P)),len(parts))
    n=sum(p**len(N) for _,N,*_ in parts)
    assert n==p**(11 if group==5 else 10)
    led13.append((anc,q0,h,signature,n,p**23))
'''
patch("v1==(143,84,13,2,5)","v1==(551,292,53,10,5)")
span("    ('nodes((1,)+(2,)*5,12)", "    ('items())%p**8", "")
patch("s=s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')\n","")
patch("def inspect13(",reader+"def inspect13(")
span("    if anc[-1]!=", "    assert all(sum(",mask)

gate=r'''        assert m==(13 if group==4 else 12)
        z=(0,)*m
        deg=tuple(max((sum(e) for e,c in G.items() if c[j]),default=-1)
                  for j in range(5))
        f=val(G,z,5)
        J=r.jacobian(G,z,5)
        I=[j for j,k in enumerate(deg) if k<=1]
        N=[j for j,k in enumerate(deg) if k>1]
        A=r.Frame([J[j] for j in I],m)
        x=A.solve(tuple(-f[j]%p for j in I))
        n,t0,kind=0,z,"constant"
        if x is not None and not N:
            t0,n,kind=x,p**(m-A.rank),"affine"
        elif x is not None:
            assert len(N)==1 and deg[N[0]]==2
            i=N[0]
            quad={e:(c[i],) for e,c in G.items() if sum(e)==2 and c[i]}
            Hess=[r.jacobian(quad,r.unit(m,j),1)[0] for j in range(m)]
            B0=r.Frame([J[j] for j in I]+Hess,m)
            w=next(w for w in B0.right if r.dot(J[i],w)%p)
            k=-val(G,x,5)[i]*pow(r.dot(J[i],w)%p,-1,p)%p
            t0,n,kind=r.add(x,w,k),p**(m-A.rank-1),"radical"
        else:
            assert any(deg[j]==0 and f[j] for j in I)
        assert not n or not any(val(G,t0,5))
        tab.append((kind,deg,f[1] if deg[1]<=0 else None,n))
'''
span("        def g(e,j):","        for positive in",gate)
patch("        for positive in (False,True):",
      "        for positive in (False,True):\n            t=t0")
receipt=r'''
    exceptional=(anc[2][0],anc[-1])==(77,(15,0,0,7,0,0,0))
    if group<4:
        target={("radical",(2,-1,-1,-1,-1),0,p**11):121 if exceptional else 11}
        if not exceptional:
            target.update({("constant",(2,0,-1,-1,-1),j,0):11 for j in range(1,p)})
    elif group==4:
        target={("radical",(2,1,-1,-1,-1),None,p**11):11}
    else:
        target={("affine",(1,-1,-1,-1,-1),0,p**11):121}
        target.update({("constant",(1,0,-1,-1,-1),j,0):121 for j in range(1,p)})
    assert Counter(tab)==target,(anc,q0)
    row=(anc,q0,h,signature,tuple(sorted(Counter(t[-1] for t in bundle).items())),
         sum(t[-1] for t in bundle),r.digest(sorted(bundle)))
    led14.append(row)
'''
span("    row=(q0,h","\nsys.argv=",receipt)
s=s[:s.index("\npatch('exec(mid)'")]+"\nexec(s)\n"
env={"GROUP":g}
sys.argv=[ancestor,stack]
exec(compile(s,"<K5(1)>","exec"),env)
r,hi,lo=env["r"],env["led14"],env["led13"]
assert len(hi)==len({(a,q) for a,q,*_ in hi})==len(lo)
assert len(hi)==(211 if g<0 else (44,22,55,55,33,2)[g])
N=sum(t[-2] for t in hi)*11**23
assert N==(31 if g<0 else (4,2,5,15,3,2)[g])*11**36
print("K51",g,len(hi),N,r.digest(sorted(hi)),
      r.digest(sorted(t[:3] for t in hi)))
data=json.dumps(sorted(hi),separators=(',',':')).encode()
print("LEDGER64",base64.b64encode(zlib.compress(data)).decode())
