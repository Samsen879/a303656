import os
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from json import dumps, loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent


def pins():
    for r in loads((ROOT/"source-map.json").read_text())["sources"]:
        b=(ROOT/r["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==r["git_blob"]
    if (ROOT/"manifest.json").exists():
        for r in loads((ROOT/"manifest.json").read_text())["files"]:
            b=(ROOT/r["path"]).read_bytes()
            assert (len(b),sha256(b).hexdigest())==(r["bytes"],r["sha256"])


def factors(n):
    d=2
    out={}
    while d*d<=n:
        while n%d==0:
            n//=d
            out[d]=out.get(d,0)+1
        d+=1
    if n>1:
        out[n]=1
    return out


def inert(p):
    return p%4==3 and factors(p)=={p:1}


def exact_order(n,one):
    assert one(n)
    for p in factors(n):
        while n%p==0 and one(n//p):
            n//=p
    return n



def haar():
    seeds=(7,19,31,11,71)
    assert 566731091%216==11 and all(566731091%p==3 for p in seeds)
    sieve=bytearray(b"\1")*464
    sieve[:2]=b"\0\0"
    for i in range(2,isqrt(463)+1):
        if sieve[i]:
            sieve[i*i::i]=b"\0"*((463-i*i)//i+1)
    def order(a,p):
        return exact_order(p-1,lambda n:pow(a,n,p)==1)
    def row(p):
        a,b=order(9,p),order(pow(5,18,p),p)
        Y=max([p]+[q**(e+1) for N in (a,b) for q,e in factors(N).items()])
        return Y,a,b,a//gcd(a,315),b//gcd(b,5)
    rows={p:row(p) for p in range(7,464,4) if sieve[p] and p not in seeds}
    transitions=[(Y,p,a,b) for p,(Y,a,b,_,_) in rows.items() if 211<Y<=331]
    assert sorted(transitions)==[(243,163,81,3),(271,271,15,3),(289,103,17,17),
                                 (289,239,119,119),(307,307,17,17),(331,331,165,55)]
    old={p:(a,b) for p,(Y,_,__,a,b) in rows.items() if Y<463}
    assert rows[463][-2:]==(11,77)
    assert [p for p,(Y,*_) in rows.items() if Y==463]==[463]
    assert all(a%7 for a,b in old.values())
    v7={p for p,(a,b) in old.items() if b%7==0}
    b11={p for p,(a,b) in old.items() if a%11==0 or b%11==0}
    assert v7=={43,127,211,239,379} and b11=={23,67,199,331,419} and v7.isdisjoint(b11)
    assert all(a%11 and b%11 and b%49 for p in v7 for a,b in (old[p],))
    assert old[43]==(1,7)
    assert {p for p in b11 if rows[p][0]<=330}=={23,67,199}
    assert all(old[p]==(11,11) for p in b11 if p!=419)
    assert old[419]==(209,209)
    other=set(old)-v7-b11
    reserve=1-sum(F(1,max(old[p])) for p in other)
    assert len(other)==9 and reserve==F(5084,188955)
    def read(p,i,j):
        return (pow(9,315*i,p)+pow(5,5+90*j,p))%p
    def mat(p,I,J):
        return [read(p,i,j) for i in I for j in J]
    def mask(R):
        masks={}
        for i,t in enumerate(R):
            masks[t]=masks.get(t,0)|(1<<i)
        return set(masks.values())|{0}
    table={p:mat(p,range(11),range(11)) for p in (23,67,199,331)}
    L,M,N=(mask(table[p]) for p in (23,67,199))
    two={l|m for l in L for m in M}
    assert max(t.bit_count() for t in two)==21
    assert max((t|n).bit_count() for t in two for n in N)==23
    assert max(Counter(table[199]).values())==max(Counter(table[331]).values())==2
    oldpoints=[i for i in range(121) if table[23][i]!=0 and table[67][i]!=0 and table[199][i]!=141]
    dead=[i for i in oldpoints if table[331][i]==57]
    assert len(oldpoints)==98 and len(dead)==2
    assert all(read(43,0,j)!=3 for j in range(7))
    for p in v7-{43}:
        a,b=old[p]
        h=b//7
        assert gcd(h,7)==1
        # For fixed complement, j's seven lifts traverse a single coset of the order-seven subgroup.
        assert all(len({read(p,i,j+h*t) for t in range(7)})==7 for i in range(a) for j in range(h))
    cap419=Counter()
    for i,j in product(range(19),repeat=2):
        h=Counter(mat(419,range(i,209,19),range(j,209,19)))
        cap419[max(h.values())]+=1
    assert sum(cap419.values())==361 and max(cap419)==2
    levels={0:89,1:66,2:209,3:55,4:22,5:22}
    h=Counter(mat(463,range(11),range(77)))
    assert Counter(h[t] for t in range(463))==levels
    live=3*(121-21-2-2-2)
    filling=[]; left=live
    for n in sorted((h[t] for t in range(463)),reverse=True):
        w=min(n,left)
        filling.append(F(w,live))
        left-=w
    assert left==0 and Counter(filling)=={F(5,282):22,F(4,282):22,F(3,282):28,F(0):391}
    p=463
    a=F(1,p)
    inverse=(1-a)/p*sum(1/(1-w) for w in filling)
    collision_sum=sum((w-a)**2/(1-w) for w in filling)/(p*(1-a))
    assert inverse-1==collision_sum==F(6931293,255869337817)
    assert collision_sum<F(2709,10**8)
    incidence=[]
    for p,r in ((2003,1001),(6007,1001),(42043,7007)):
        assert inert(p)
        Y,_,b,_,rel=row(p)
        assert (Y,b)==(p,r) and rel%1001==0
        incidence.append([p,b])
    print("1267 complete 331 block 98→96 and original incidence orders")
    print("1270",len(old),"retained old rows; nine complement rows;",
          live,"minimum certified live capacity;",collision_sum,"inverse increment upper bound")
    return {"p331_sharp_minimum":"96/121","331_removed_cells":[list(divmod(i,11)) for i in dead],
            "retained_old463":[[p,*rows[p]] for p in old],"v7_rows":sorted(v7),"mod11_rows":sorted(b11),
            "complement_rows":sorted(other),"complement_union_lower":str(reserve),
            "419_profiles_by_max_multiplicity":cap419,"p463_histogram":levels,
            "certified_live_capacity":live,"atom_upper":"5/282","inverse_increment_upper":str(collision_sum),
            "incidence_rows":incidence}


def shadow():
    work=ROOT/"sources/1269"
    old=os.getcwd()
    try:
        os.chdir(work)
        with redirect_stdout(StringIO()):
            frozen=run_path("verify.py")
    finally:
        os.chdir(old)
    t,E,xp,yp=(frozen[z] for z in ("t","E","x","y"))
    # Re-evaluate the literal integer coordinates and all original forms independently.
    assert type(t) is int and len(str(t))==1100 and len(str(E))==367 and t>31
    assert not any((b-a)%5 for a,b in zip(xp,yp))
    displacement=tuple((b-a)//5 for a,b in zip(xp,yp))
    assert gcd(*displacement)==1 and sum(a*a for a in displacement)==E
    assert 2*sum(a*b for a,b in zip(xp,displacement))+5*E==1
    assert sum(a*a for a in xp)==t+4 and sum(b*b for b in yp)==t+9
    assert 1009%4==1 and factors(1009)=={1009:1} and E%1009**2==1009
    data=loads((ROOT/"inputs/wave65-arithmetic.json").read_text())["protected"]
    prior=loads((ROOT/"inputs/wave63-arithmetic.json").read_text())["1249"]
    n,T=int(prior["base"]),int(prior["step"])
    index=int(data["base"])
    assert index==n+66*(T//67)+67*T*21513 and index==frozen["index"]
    D,d=2396217167350200,2662463519278
    rows=data["dynamic"]
    primes={r["p"]:2 for r in rows}
    primes.update({3:4,7:2,11:2,19:2,23:2,31:2,67:3,479:3,3559:3,1009:2,2:6,5:1})
    Q=prod(p**e for p,e in primes.items())
    N=30*Q
    # Accumulate the continued-fraction matrix modulo N. Cube with the norm-one formula.
    a0=isqrt(d)
    A,m,q=a0,0,1
    M=(1,0,0,1)
    seen=set()
    while True:
        a,b,c,e=M
        M=((a*A+b)%N,a,(c*A+e)%N,c)
        m=q*A-m
        q,r=divmod(d-m*m,q)
        assert not r and q>0 and (m,q) not in seen
        seen.add((m,q))
        if (m,q)==(a0,1):
            break
        A=(a0+m)//q
    x,_,y,_=M
    assert len(seen)==150878 and (x*x-d*y*y)%N==1
    sy=(y*(4*x*x-1))%N
    assert not sy%30
    U,V=(4*x*x*x-3*x)%N,sy//30

    def power(k,q):
        a,b=1,0
        for bit in bin(k)[2:]:
            a,b=(2*a*a-1)%q,(2*a*b)%q
            if bit=="1":
                a,b=(U*a+D*V*b)%q,(V*a+U*b)%q
        return a,b

    def raw(k,c,e,q):
        y,w=power(k,q)
        Z=2*y*w%q
        return (c*(500*Z**4+180*Z*Z)+e)%q

    tau=raw(index,1,0,Q)
    assert (t-tau)%Q==0
    assert t%28224==0
    gates=[]
    for r in rows:
        c,e,p=(r[z] for z in ("c","e","p"))
        val=(c*t+e)%p**2
        assert inert(p) and val==r["four_residues"][0]!=0 and val%p==0
        gates.append([c,e,p,val])
    for r in data["static"]:
        c,e,p=(r[z] for z in ("c","e","p"))
        a=0
        while e%p**(a+1)==0:
            a+=1
        if p==2:
            assert (c*t+e)//2**a%4==3 and (c*t+e)%2**a==0
            gates.append([c,e,2,3])
        else:
            v=(c*t+e)%p**(a+1)
            assert inert(p) and a%2==1 and v!=0 and v%p**a==0
            gates.append([c,e,p,v])
    forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
    forms|={(2,e) for e in range(-31,90,4)}
    assert len(gates)==len(forms)==47 and {(c,e) for c,e,*_ in gates}==forms
    assert (2*t+73)%4259**2==17108403
    deep=[(4,479,102),(9,3559,939),(9,67,42)]
    assert [(t+e)%p**3 for e,p,_ in deep]==[u*p*p for _,p,u in deep]
    assert (5*t+81)%13==6 and 6 not in {i*i%13 for i in range(13)}
    assert index>max(t.bit_length(),(4*D).bit_length())
    # Unit gamma > 2 gives Z_m > gamma^(2m)/(4sqrt(D)) > 2^m > t.
    dig=sha256(str(t).encode()).hexdigest()
    assert dig=="de5f10c21756984c57b8ce8e556dc87e76454d664cd0f400af656aa4e81d774a"
    print("1269 literal 1100-digit t and 367-digit E, both norms and all 47 original negatives; protected Pell cutoff excludes t")
    return {"t":str(t),"E":str(E),"x":[str(a) for a in xp],"y":[str(a) for a in yp],
            "d":[str(a) for a in displacement],"t_sha256":dig,"Pell_target_residue_mod_1009_squared":tau%1009**2,
            "nonquartic_check_5t_plus81_mod_13":6,
            "protected_first_exponent":str(index),"original_negative_checks":gates,"local_depth_reads":deep}


if __name__=="__main__":
    pins()
    out={"haar":haar(),"1269":shadow()}
    path=ROOT/"arithmetic.json"
    if "--ledger" in sys.argv:
        path.write_text(dumps(out,indent=2)+"\n")
    elif path.exists():
        assert loads(dumps(out))==loads(path.read_text())
