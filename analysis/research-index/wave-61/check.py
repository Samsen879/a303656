from ast import literal_eval, parse
from hashlib import sha1, sha256
from itertools import product
from json import dumps, loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
SEED=(7,19,31,11,71)


def pins():
    for row in loads((ROOT/"source-map.json").read_text())["sources"]:
        b=(ROOT/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
    m=ROOT/"manifest.json"
    if m.exists():
        for row in loads(m.read_text())["files"]:
            b=(ROOT/row["path"]).read_bytes()
            assert (len(b),sha256(b).hexdigest())==(row["bytes"],row["sha256"])


def factors(n):
    a={}
    q=2
    while q*q<=n:
        while n%q==0:
            a[q]=a.get(q,1)*q
            n//=q
        q+=1
    if n>1:
        a[n]=n
    return a


def inert(p):
    return p%4==3 and p>=3 and factors(p)=={p:p}


def order(p,g):
    h=p-1
    for q in factors(h):
        while h%q==0 and pow(g,h//q,p)==1:
            h//=q
    return h


def crt(rows):
    n=prod(p for p,_ in rows)
    return sum(r*(n//p)*pow(n//p,-1,p) for p,r in rows)%n,n


def pell():
    D,d=2396217167350200,2662463519278
    assert D==900*d
    unit_rows=parse((ROOT/"sources/1238/verify_nine.py").read_text())
    orig=next(literal_eval(s.value) for s in unit_rows.body if
              any(getattr(x,"id",None)=="ROWS" for x in getattr(s,"targets",[])))
    old={(c,e):p for c,e,p,*_ in orig}
    good={(1,32):(2467,978),(2,9):(163,133),(2,73):(4259,4017),(2,13):(331,183),
          (2,41):(467,26),(2,53):(751,488),(2,81):(347,267)}
    replace={(1,34):(103,63),(1,37):(239,226),(2,37):(1187,649)}
    N=30*lcm(84,81,*(p*p for p in (3,7,11,19,23,31)),
             *old.values(),*(p*p for p,_ in (good|replace).values()))
    a0=isqrt(d)
    assert a0*a0<d
    # Reconstruct through a modular product of continued-fraction matrices.
    matrix=(1,0,0,1)
    A,P,Q=a0,0,1
    states=set()
    while True:
        a,b,c,e=matrix
        matrix=((a*A+b)%N,a,(c*A+e)%N,c)
        P=Q*A-P
        Q,rem=divmod(d-P*P,Q)
        assert not rem and Q>0 and (P,Q) not in states
        states.add((P,Q))
        if (P,Q)==(a0,1):
            break
        A=(P+a0)//Q
    assert len(states)==150878
    x,_,y,_=matrix
    assert (x*x-d*y*y)%N==1
    sy=((4*x*x-1)*y)%N
    assert sy%30==0
    U,V=(4*x**3-3*x)%N,sy//30

    def gp(k,q):
        # Doubling uses only the norm-one identity, followed by a single generator step.
        u,v=1,0
        for bit in bin(k)[2:]:
            u,v=(2*u*u-1)%q,(2*u*v)%q
            if bit=="1":
                u,v=(U*u+D*V*v)%q,(V*u+U*v)%q
        return u,v

    def Zsq(k,q):
        u,v=gp(k,q)
        return (2*u*v)**2%q

    def poly(z,c,e):
        return c*(500*z*z+180*z)+e

    K,H=91826586756062007552,164752620771587045080
    rows=[]
    for (c,e),p in sorted(old.items()):
        assert inert(p) and D%p
        # Split / nonsplit norm-one group order, then reduce step order by its factors.
        chi=1 if pow(D,(p-1)//2,p)==1 else -1
        r=p-chi
        assert gp(H*r,p)==(1,0)
        for q in factors(r):
            while r%q==0 and gp(H*(r//q),p)==(1,0):
                r//=q
        roots={z for z in range(p) if poly(z,c,e)%p==0}
        visited={Zsq(K+H*i,p) for i in range(r)}
        hit=sorted(roots&visited)
        assert bool(hit)==((c,e) in good)
        rows.append({"c":c,"e":e,"p":p,"incoming_unit_orbit_length":r,
                     "Z_squared_roots_mod_p":sorted(roots),"reachable_Z_squared_roots":hit})
    assert len(rows)==24 and sum(not r["reachable_Z_squared_roots"] for r in rows)==17

    j,C=crt(((3,0),(27473,43),(108811,106),(35297,8),(10063,24)))
    assert (j,C)==(1401055429831988967,3185410520614835199)
    n,T=K+H*j,H*C
    n0,T0=n,T
    for a,m in ((23,28441),(119,703891)):
        n,T=n+a*T,m*T
    assert (n,T)==(1776202894214605029591072187094433950599921752,
                   10506256912702922159396711569052628046016814686520)
    assert all(gp(k,84)[1]==0 and gp(t,84)==(1,0) for k,t in ((n,T),(n0,T0)))
    assert all(old[key]==p for key,(p,_) in good.items())
    assert set(replace)<=set(old)-set(good)
    large=[]
    for (c,e),(p,h) in sorted((good|replace).items()):
        assert inert(p) and 0<h<p
        q=p*p
        assert gp(4*T,q)==(1,0)
        raw=[poly(Zsq(n+T*i,q),c,e)%q for i in range(4)]
        assert raw==[p*h]*4
        length=next(i for i in (1,2,4) if gp(i*T,q)==(1,0))
        inter=None
        if (c,e) in good:
            assert gp(4*T0,q)==(1,0)
            inter=[poly(Zsq(n0+T0*i,q),c,e)%q for i in range(4)]
            assert inter==[p*h]*4
        large.append({"c":c,"e":e,"p":p,"unit_period":length,"four_residues":raw,
                      "intermediate_four_residues":inter,"original_assignment":(c,e) in good})

    def val(m,p):
        k=0
        while m%p==0:
            m//=p
            k+=1
        return k

    small=[]
    forms=set([(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)]
              +[(2,e) for e in range(-31,90,4)])
    assert len(forms)==47
    for c,e in sorted(forms-set(old)):
        a=val(e,2)
        if a+2<=6 and (e//2**a)%4==3:
            small.append({"c":c,"e":e,"p":2,"valuation":a,"odd_part_mod4":3})
            continue
        p=next(p for p in (3,7,11,19,23,31) if val(e,p) in (1,3))
        a=val(e,p)
        q=p**(a+1)
        checks=[]
        for start,step in ((n,T),(n0,T0)):
            k=1
            while gp(step*k,q)!=(1,0):
                k+=1
                assert k<=q*q
            v=[poly(Zsq(start+step*i,q),c,e)%q for i in range(k)]
            assert all(r and val(r,p)==a for r in v)
            checks.append(v)
        small.append({"c":c,"e":e,"p":p,"valuation":a,"cycle_length":len(checks[0]),"residues":checks[0],
                      "intermediate_cycle_length":len(checks[1]),"intermediate_residues":checks[1]})
    assert len(small)==23
    assert len(forms-(set(good)|set(replace)|{(r["c"],r["e"]) for r in small}))==14
    print("1238 17/24 assigned no-root orbits; 40/40 p^2 values; 23 static gates; common 33/47")
    return {"n":str(n),"T":str(T),"intermediate_original30_base":str(n0),"intermediate_original30_step":str(T0),"original_orbits":rows,"large_joint_gates":large,
            "small_joint_gates":small,"unsettled":sorted(forms-(set(good)|set(replace)|{(r["c"],r["e"]) for r in small}))}


def chain_and_bridge():
    def read(p,u,v):
        return (pow(9,u,p)+pow(5,5+18*v,p))%p

    ps=(19927,163,487,1459)
    target=(3126,66,263,912)
    data=[]
    rejected=[]
    for k,(p,t) in enumerate(zip(ps,target),3):
        x=pow(3,3**(k-1),p)
        assert inert(p) and (x*x-x+1)%p==0
        assert order(p,3)==2*3**k
        r=(order(p,9),order(p,pow(5,18,p)))
        A=max([p]+[ell*w for b in r for ell,w in factors(b).items()])
        hit=[i for i in range(81) if read(p,315*i,0)==t]
        rejected+=hit
        data.append({"p":p,"orders":r,"retained_activation":A,"rejected_indices":hit})
    assert [r["retained_activation"] for r in data]==[19927,243,729,2187]
    assert [len(r["rejected_indices"]) for r in data]==[27,9,3,1]
    assert len(set(rejected))==len(rejected)==40
    seed_targets=[(p,3) for p in SEED]
    assert all(read(p,315*i,0)!=3 for p in SEED for i in range(81))
    assert crt([(216,11)]+seed_targets+list(zip(ps,target)))==(502878783258917084099,1605210153547962271464)

    qs=(163,19531,379)
    ban=(109,3206,284)
    assert all(inert(p) for p in qs) and 19531==(5**7-1)//4
    assert [tuple(order(p,b) for b in (9,pow(5,18,p))) for p in qs]==[(81,3),(3255,7),(189,7)]
    assert order(19531,5)==7
    good=[]
    removed=[]
    before=[]
    for i,j in product(range(9),range(7)):
        u,v=2+9765*i,15*j
        assert all(read(p,u,v)!=3 for p in SEED)
        if (read(qs[0],u,v)!=ban[0] and read(qs[1],u,v)!=ban[1]):
            assert i>0 and j>0
            before.append((i,j))
            (good if read(qs[2],u,v)!=ban[2] else removed).append((i,j))
    assert len(before)==48 and len(good)==42 and len(removed)==6
    assert {i for i,j in good}==set(range(1,9)) and {j for i,j in good}==set(range(1,7))
    minor=[[int((i,j) in good) for j in (3,4)] for i in (1,2)]
    assert minor==[[1,0],[0,1]]
    assert crt([(216,11)]+seed_targets+list(zip(qs,ban)))==(551432776909153835,839207611548355896)

    # Explicit countercontrols to exact marginalization onto a frozen opposite-axis residue.
    t1={read(19927,315*i,0) for i in range(3)}
    t2={read(19927,315*i,5) for i in range(3)}
    c1=min(t1-t2)
    assert sum(read(19927,315*i,0)==c1 for i in range(3))==1
    assert not any(read(19927,315*i,5)==c1 for i in range(3))
    t3={read(19531,0,5*j) for j in range(7)}
    t4={read(19531,315,5*j) for j in range(7)}
    c2=min(t3-t4)
    assert sum(read(19531,0,5*j)==c2 for j in range(7))==1
    assert not any(read(19531,315,5*j)==c2 for j in range(7))
    assert all(read(p,u,v)!=3 for p in SEED for u,v in [(315*i,5*b) for i in range(3) for b in range(2)]
               +[(315*a,5*j) for a in range(2) for j in range(7)])
    print("1239 41/81, true activations", [r["retained_activation"] for r in data])
    print("1243 48 to 42, rank two, opposite-axis mass countercontrols", c1,c2)
    return data,{"before":before,"removed":removed,"live":good,"minor":minor,
                 "opposite_axis_counters":[{"p":19927,"opposite_axis":"v","shift":5,"target":c1},
                                           {"p":19531,"opposite_axis":"u","shift":315,"target":c2}]}


if __name__=="__main__":
    pins()
    p=pell()
    c,b=chain_and_bridge()
    d={"1238":p,"1239":c,"1243":b}
    o=ROOT/"arithmetic.json"
    if "--ledger" in sys.argv:
        o.write_text(dumps(d,indent=2)+"\n")
    elif o.exists():
        assert loads(dumps(d))==loads(o.read_text())
