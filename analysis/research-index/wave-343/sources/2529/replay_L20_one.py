import sys
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path

PIN="e88b16b5a822adebab264c2bc21a7e98aa8b654386731465bcea6224aa08598d"

def pinned(path):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==PIN
    return b.decode()

def swap(s,old,new):
    assert s.count(old)==1,old
    return s.replace(old,new,1)

def replay(fibers, cycle, ranked, prefix, base, root, stage):
    s=pinned(fibers)
    for old,new in (
        ("r(F(9,8)*(M*","r(F(1)*(M*"),
        ("r(F(9,16)*Phi)","r(F(1,2)*Phi)"),
        ("141833554394002967,141801436671363936",
         "134828007800172710,134795890077533679"),
    ):
        s=swap(s,old,new)
    env={"__name__":"audit"}
    exec(compile(s,"<pinned L20 fibers>","exec"),env)
    env["replay"](cycle,ranked,prefix,base,root,stage)

def native(fibers, cycle):
    s=swap(pinned(fibers),
           "cap=F(1) if (L<a and M<b) or d%349==0 else F(9,8)",
           "cap=F(1)")
    env={"__name__":"audit"}
    exec(compile(s,"<native factor-one control>","exec"),env)
    env["controls"](cycle)

def certificate():
    import sympy as s
    m,v,h,u,w,t=s.symbols("m v h u w t")
    n=1-v
    d=1-m
    e=m*v+h*d
    k=(h-v)/n
    x=h*h*d/m
    g=1/(1+m)
    H=s.Rational(1,2)
    tests=[
        ("v0",v,e*v/n,v,0,1,0,g),
        ("v1",v,e/m,v,0,1,g,1),
        ("nm0",n/m,e/m,n/m,0,1,g,1),
        ("nm1",n/m,e/m,v+k*n*d/m,H,1,0,H),
        ("nm2",n/m,e/m,h,0,H,0,H),
        ("nm3",n/m,e/m,v+k*(n/m-v),H,1,H,g),
        ("nm4",n/m,e/m,h,0,H,H,d),
        ("nm5",n/m,e/m,v+k*(n/m-v),0,H,d,g),
        ("vm0",v/m,e*v/(m*n),v+k*v*d/m,0,H,0,m),
        ("vm1",v/m,e*v/(m*n),v+k*v*d/m,H,1,0,H),
        ("vm2",v/m,e/m,v+k*v*d/m,H,1,H,m),
        ("nd0",n/d,e/d,h,0,H,0,m),
        ("nd1",n/d,e/m,h,H,1,0,m),
        ("one0",1,e/n,h,0,H,m,d),
        ("one1",1,e/m,h,0,H,d,1),
        ("one2",1,e/m,h,H,1,m,1),
    ]
    total=0
    for name,r,P,N,ml,mh,vl,vh in tests:
        p=s.cancel((x+r*v/n-e*(P+N))*m*n*d)
        p=s.cancel(p.subs(h,v+(1-v)*u).subs(v,vl+(vh-vl)*w)*(1+m)**4)
        T=s.Poly(p.subs(m,ml+(mh-ml)*t),t,u,w)
        ds=tuple(T.degree(q) for q in (t,u,w))
        values=[]
        for J in product(*(range(j+1) for j in ds)):
            c=F(0)
            for I,a in T.terms():
                if all(ii<=jj for ii,jj in zip(I,J)):
                    y=F(int(a.p),int(a.q))
                    for ii,jj,dd in zip(I,J,ds):
                        y*=F(comb(jj,ii),comb(dd,ii))
                    c+=y
            values.append(c)
        assert min(values)==0,(name,min(values))
        total+=len(values)
    print("nonnegative Bernstein coefficients",len(tests),total,flush=True)

if __name__=="__main__":
    if sys.argv[1:]==["--certificate"]:
        certificate()
    elif sys.argv[1]=="--native":
        native(*sys.argv[2:4])
    else:
        stage=sys.argv[7] if len(sys.argv)>7 else "full"
        replay(*sys.argv[1:7],stage)
