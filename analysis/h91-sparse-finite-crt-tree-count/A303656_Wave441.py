#!/usr/bin/env python3
"""Independent six-row CRT audit: Pell lifts, closed form, and digit atoms."""
from ast import Assign,Name,literal_eval,parse
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,isqrt,lcm,prod
from pathlib import Path
from runpy import run_path
import sys

SOURCE = {
    "PROOF.md":"8c7c3e3288ff524eac49231afe86d022c374672939c1253b795aa46a723ea45d",
    "h91_finite_crt_tree.py":"8cf4db55e43d75b634630855c4d20b454ea3953d010da5a2af900138f9fd42eb",
    "h91_first_joint_odd_veto.py":"d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c",
    "h91_oriented_relative_norm.py":"92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975",
}
PARAMETERS=((10079,5039),(161263,10079),(1523,761),(3547,197),(13003,197),(66587,13*197))
EXPECTED_ROOTS=((3043,3975),(3013,5656),(92,341),(88,166),(90,164),(1725,))
EXPECTED={
    1:(74659465538634288313127744741168383,72879224468447307093604280028355641),
    3:(4314966642859531266245602643329006556815525168211788477780065134236256065977447612367,
       4212077057255265331107241301308942400032872733885243176742236131691486168786843485763),
}


def source(directory):
    raw={}
    for name,pin in SOURCE.items():
        raw[name]=(directory/name).read_bytes()
        assert sha256(raw[name]).hexdigest()==pin,name
    env={}
    for node in parse(raw["h91_first_joint_odd_veto.py"]).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name):
            name=node.targets[0].id
            if name in {"E","S","GAMMA"}:
                env[name]=literal_eval(node.value)
    return env["E"],env["S"],env["GAMMA"]


def mul(a,b,m):
    x,z=a
    y,w=b
    return ((x*y+250*z*w)%m,(x*w+z*y)%m)


def power(g,n,m):
    # Left-to-right binary powering, independent of the signed CRT code.
    out=(1,0)
    for digit in bin(n)[2:]:
        out=mul(out,out,m)
        if digit=="1":
            out=mul(out,g,m)
    return out


def value(z):
    return (100*z*z+36)*z*z+5


def native_rows(E,S,g,cap):
    terms,roots_all,first_lifts=[],[],[]
    for p,d in PARAMETERS:
        assert all(p%d0 for d0 in range(2,isqrt(p)+1)) and p%4==3
        base=power(g,E,p)
        step=power(g,S,p)
        point=base
        roots=[]
        for t in range(d):
            if value(point[1])%p==0:
                roots.append(t)
            point=mul(point,step,p)
            assert (point==base)==(t==d-1)
        roots_all.append(tuple(roots))
        xp,zp=power(g,S*d,p*p)
        assert xp==1 and zp%p==0 and zp
        c=zp//p
        row=[(1,0,1)]
        children=[]
        for t in roots:
            parent=t
            X0,Z0=power(g,E+S*t,p)
            slope=X0*(400*Z0**3+72*Z0)*c%p
            assert gcd(slope,p)==1
            period=d
            for e in range(1,cap+1):
                unit=p**e
                _,z=power(g,E+S*parent,unit*p)
                v=value(z)
                assert v%unit==0
                digit=(-v//unit)*pow(slope,-1,p)%p
                child=parent+digit*period
                _,actual=power(g,E+S*child,unit*p)
                assert value(actual)%(unit*p)==0
                if e==1:
                    children.append(child%p)
                if e%2:
                    row.extend([(-1,parent,period),(1,child,period*p)])
                parent,period=child,period*p
        terms.append(row)
        first_lifts.append(tuple(children))
    assert tuple(roots_all)==EXPECTED_ROOTS
    assert set(first_lifts[0])=={7390,1279}
    return terms,roots_all,first_lifts


def factor(n):
    result={}
    v=2
    while v*v<=n:
        if n%v==0:
            power=1
            while n%v==0:
                power*=v
                n//=v
            result[v]=power
        v+=1
    if n>1:
        result[n]=n
    return result


def reverse_digits(a,p,n):
    # Reverse the j low digits of a residue mod n=p^j.
    r=0
    while n>1:
        a,t=divmod(a,p)
        r=r*p+t
        n//=p
    return r


def partition(p,balls,domain):
    # In the digit-reversal coordinate a p-adic ball is a half-open interval.
    # Sweep all boundaries, using lengths as prefix-signature multiplicities.
    intervals={}
    for a,m in balls:
        size=domain//m
        lo=reverse_digits(a,p,m)*size
        intervals[a,m]=(lo,lo+size)
    cuts=sorted({0,domain}|{z for lohi in intervals.values() for z in lohi})
    weighted=defaultdict(int)
    for lo,hi in zip(cuts,cuts[1:]):
        membership=frozenset(key for key,(l,r) in intervals.items() if l<=lo<r)
        weighted[membership]+=hi-lo
    assert len(weighted)<=len(balls)+1 and sum(weighted.values())==domain
    for a,m in balls:
        assert sum(v for s,v in weighted.items() if (a,m) in s)==domain//m
    return weighted


def forest(terms):
    # Independent contraction by leaf removal, with generic signed weights.
    M=lcm(*(m for row in terms for _,_,m in row))
    scope=defaultdict(set)
    weights,states={},{}
    edges=defaultdict(set)
    cache={}
    for i,row in enumerate(terms):
        ids=('row',i)
        weights[ids]=[c for c,_,_ in row]
        reads=[]
        for _,a,m in row:
            if m not in cache:
                cache[m]=factor(m)
            at={p:(a%q,q) for p,q in cache[m].items()}
            for p,key in at.items():
                scope[p].add(key)
                node=('prime',p)
                edges[ids].add(node)
                edges[node].add(ids)
            reads.append(at)
        states[ids]=reads
    shapes={}
    for p,power in factor(M).items():
        node=('prime',p)
        atoms=partition(p,scope[p],power)
        states[node]=list(atoms)
        weights[node]=list(atoms.values())
        shapes[p]=tuple(sorted(weights[node]))
    remaining=set(weights)
    answer,work=1,0
    signed=False
    while remaining:
        node=min((v for v in remaining if len(edges[v])<=1),default=None)
        if node is None:
            raise ValueError("cyclic incidence input")
        remaining.remove(node)
        vals=weights[node]
        signed |= any(x<0 for x in vals)
        if not edges[node]:
            answer*=sum(vals)
            continue
        peer=edges[node].pop()
        edges[peer].remove(node)
        work+=len(vals)*len(weights[peer])
        message=[]
        for j,ps in enumerate(states[peer]):
            acc=0
            for ns,v in zip(states[node],vals,strict=True):
                reads,atom,p=(ns,ps,peer[1]) if node[0]=="row" else (ps,ns,node[1])
                if p not in reads or reads[p] in atom:
                    acc+=v
            message.append(acc*weights[peer][j])
        weights[peer]=message
    return M,answer,work,shapes,signed


def closed_form(cap,roots,children):
    masses=[]
    for (p,d),row in zip(PARAMETERS,roots,strict=True):
        masses.append(F(len(row),d)*sum(F(p-1,p**e) for e in range(1,cap+1,2)))
    a,b,c,d,e,f=masses
    # The p-child digit and next row's tame roots are disjoint. The
    # latter's hits therefore see exactly the two 5039 root classes
    # at 10079, without a 10079 lift exclusion on them.
    assert set(children[0]).isdisjoint(roots[1])
    cross=F(2,5039)*b
    # The central coordinate has pairwise disjoint native read roots.
    central=[{r%197 for r in row} for row in roots[3:]]
    assert len(set.union(*central))==sum(map(len,central))==5
    assert central==[{88,166},{90,164},{149}]
    star=1-d-e-f
    missing_edge=(1-d-e)*(1-e-f)/(1-e)
    assert missing_edge-star==d*f/(1-e)>0
    assert (1-d)*(1-e)*(1-f)>star
    return (1-a-b+cross)*(1-c)*star, cross*(1-c)*star


def controls(E,S,g,src):
    p=4259
    assert power(g,S,p*p)==(1,0)
    assert (2*(5*value(power(g,E,p*p)[1])-25)+73)%(p*p)==4259*4017
    assert (20**2+10**2,2*(20*4+10*1),4**2+1**2)==(500,180,17)
    for t,p in ((88,3547),(90,13003),(1725,66587)):
        assert value(power(g,E+S*t,p*p)[1])%p==0
        assert value(power(g,E+S*t,p*p)[1])%(p*p)!=0

    # Prove signed weights are retained with a small direct signed component.
    example=[[(-2,0,3),(1,1,9)],[(4,0,1),(-1,1,3)]]
    expected=sum(prod(sum(c for c,a,m in row if t%m==a) for row in example) for t in range(9))
    assert forest(example)[:2]==(9,expected)==(9,-21)
    synthetic=[[(1,0,15)],[(1,0,15)]]
    assert sum(t%15==0 for t in range(15))==1
    # Check the pinned implementation rejects cycles. No call to its main.
    original=run_path(str(src/"h91_finite_crt_tree.py"))["forest_count"]
    try:
        original(synthetic)
    except AssertionError as e:
        assert "not a forest" in str(e)
    else:
        raise AssertionError("the pinned routine accepted a cyclic graph")


def main(path):
    E,S,g=source(path)
    assert g[0]**2-250*g[1]**2==1
    controls(E,S,g,path)
    for cap in (1,3):
        terms,roots,children=native_rows(E,S,g,cap)
        M,n,pairs,shapes,negative=forest(terms)
        assert M==lcm(*(d*p**cap for p,d in PARAMETERS))
        expected,mixed=closed_form(cap,roots,children)
        assert F(n,M)==expected and (M,n)==EXPECTED[cap] and negative
        # Four other rows pass while both native chain rows hit.
        mix=[[(-c,a,m) for c,a,m in row[1:]] if i<2 else row
             for i,row in enumerate(terms)]
        assert F(forest(mix)[1],M)==mixed
        assert pairs=={1:230,3:636}[cap]
        assert prod(map(len,terms))=={1:9375,3:295245}[cap]
        assert shapes[197]==(1,1,1,1,1,192)
        assert shapes[10079] == {
            1:(1,1,1,1,10075),
            3:(1,1,10078,10078,101576162,101576162,101586241,101586241,1023481378075),
        }[cap]
        print("cap",cap,"period",M,"survivors",n)
    print("PASS: native roots/lifts, exact digit atoms, signed forest and triangle control")


if __name__=="__main__":
    assert len(sys.argv)==2,"give the pinned #3189 source directory"
    main(Path(sys.argv[1]))
