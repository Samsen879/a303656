#!/usr/bin/env python3
"""Independent raw-row CRT and variable-depth H91 finite-panel audit."""
from ast import Assign, Name, literal_eval, parse
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from runpy import run_path

HOME=Path(__file__).resolve().parent
LO,HI=-10**12,10**12
TARGET=1761212070084


def pin(name,sha):
    data=(HOME/name).read_bytes()
    assert sha256(data).hexdigest()==sha,name
    return data


def sources():
    base=pin("base_plane_verify.py","c2bb20cafe56260538ed6d7effed32f68f7f690e59ef4a0a9559c0f12a7cd67c")
    pin("verify.py","5b5c9761822afdbc707cf51290a250ffd69d44d3ec2797a380fef6559062f250")
    pin("roots.py","f78f25c309b4d17614b5ced3cd2668c616f6fe2cc1e3ea4e1ac137dc679d626c")
    const={}
    for node in parse(base).body:
        if isinstance(node,Assign) and len(node.targets)==1 and isinstance(node.targets[0],Name):
            name=node.targets[0].id
            if name in ("R","M"):
                const[name]=literal_eval(node.value)
    return const["R"],const["M"],run_path(str(HOME/"roots.py"))


def w(z):
    q=z*z
    return (100*q+36)*q+5


class SignedOrbit:
    def __init__(self,R,M,aux):
        self.R,self.M=R,M
        self.power,self.mul,self.unit=aux["power"],aux["mul"],aux["UNIT"]
        self.cells=aux["algebraic_rows"](R,M)
        self.roots={}
        self.masks={}
        for p,(T,roots,digits) in sorted(self.cells.items()):
            q=p*p
            g,h=self.power(self.unit,2*M*T,q)
            assert (g%p,h%p)==(1,0)
            g1,h1=(g-1)//p,h//p
            first={}
            for root in roots:
                u,z=self.at(root,p)
                # Derivative in the direction of the normalized Pell step.
                slope=(400*z**3+72*z)*(z*g1+u*h1)%p
                assert slope
                b=self.lift(p,root,T,1,slope)
                assert b%T==root and b%p==digits[len(first)]
                first[root]=(b,slope)
            self.roots[p]=(T,first)
            self.masks[p]=(T,frozenset(first),frozenset(b for b,_ in first.values()))
        assert len(self.roots)==103 and sum(len(x) for _,x in self.roots.values())==221

    def at(self,k,q):
        exponent=2*(self.R+self.M*k)
        a=self.unit if exponent>=0 else (self.unit[0],-self.unit[1])
        return self.power(a,abs(exponent),q)

    def lift(self,p,a,m,e,slope):
        scale=p**e
        q=scale*p
        v=w(self.at(a,q)[1])%q
        assert 0<=a<m and v%scale==0
        b=a+m*((-(v//scale)*pow(slope,-1,p))%p)
        # Check the affine formula on both signed sides and at the new root.
        assert (w(self.at(a-m,q)[1])-v)%q==(-scale*slope)%q
        assert (w(self.at(a+m,q)[1])-v)%q==scale*slope%q
        assert w(self.at(b,q)[1])%q==0
        return b

    def permits(self,k):
        return all(k%T not in roots or k%(T*p) in first
                   for p,(T,roots,first) in self.masks.items())

    def depth(self,p,k,e=0):
        # Positive integer W guarantees an eventual nonzero residue.
        q=p**(e+1)
        while True:
            n=w(self.at(k,q)[1])%q
            if n:
                assert n%p**e==0
                return e,n//p**e
            e+=1
            q*=p

    def direct(self,k):
        return {p:(v,digit) for p in self.roots
                for v,digit in (self.depth(p,k),) if v}


def progression(a,m,lo,hi):
    low=(lo-a+m-1)//m
    high=(hi-a)//m
    return range(a+m*low,a+m*(high+1),m)


def raw_depth_two(masks,join,lo,hi):
    if hi<lo:
        return (0,0),{}
    rows=[]
    # Expand the individual raw rows, with no component contraction.
    for p,(T,R,J) in masks.items():
        q=T*p
        rows.append((T,q,R,J,tuple((a,T,-1) for a in sorted(R))+
                               tuple((b,q,1) for b in sorted(J))))
    rows.sort(key=lambda row:-row[1])
    n=len(rows)
    stats=Counter()
    def visit(start,a,m):
        at=(lo-a+m-1)//m
        end=(hi-a)//m
        count=end-at+1
        if count<=0:
            return 0,0
        if count<=3:
            neg=pos=0
            stats[count]+=1
            for i in range(at,end+1):
                k=a+m*i
                if all(k%T not in R or k%q in J for T,q,R,J,_ in rows[start:]):
                    neg+=k<0
                    pos+=k>=0
            return neg,pos
        neg=max(0,min(end,(-1-a)//m)-at+1)
        pos=count-neg
        stats[0]+=1
        for j in range(start,n):
            for b,q,sign in rows[j][4]:
                node=join(a,m,b,q)
                if node is not None:
                    u,v=visit(j+1,*node)
                    neg+=sign*u
                    pos+=sign*v
        return neg,pos
    return visit(0,0,1),dict(sorted(stats.items()))


def walk(orbit,lo,hi):
    odd=defaultdict(list)
    singles=defaultdict(list)
    splits=Counter()
    closed=Counter()
    for p,(T,branches) in orbit.roots.items():
        for b,slope in branches.values():
            a,m,e=b,T*p,2
            while True:
                occupied=progression(a,m,lo,hi)
                n=len(occupied)
                assert n==(hi-a)//m-(lo-1-a)//m
                if not n:
                    closed[e]+=1
                    break
                if n==1:
                    singles[occupied[0]].append((p,e))
                    closed[-e]+=1
                    break
                splits[e]+=1
                b=orbit.lift(p,a,m,e,slope)
                step=p*m
                if e%2:
                    for k in occupied:
                        if (k-b)%step:
                            odd[k].append((p,e))
                a,m,e=b,step,e+1
    return odd,singles,dict(sorted(splits.items())),dict(sorted(closed.items()))


def verify_witness(orbit,k,prime,e,digit):
    actual=orbit.direct(k)
    assert actual[prime]==(e,digit)
    assert w(orbit.at(k,prime**(e+1))[1])%(prime**(e+1))==digit*prime**e
    return actual


def overlap_control(orbit,join,odd):
    multi=sorted(k for k,data in odd.items() if len(data)>1)
    if multi:
        k=multi[0]
        print("Two physical odd shells overlap in the audited window",k,odd[k],orbit.direct(k))
        return
    # Construct a genuine two-shell intersection from actual roots if the
    # headline window happens not to contain one. It is a separate control.
    classes=[]
    for p,(T,roots) in orbit.roots.items():
        for a,s in roots.values():
            b=orbit.lift(p,a,T*p,2,s)
            c=orbit.lift(p,b,T*p*p,3,s)
            classes.append((p,b,T*p*p,c,T*p**3))
    for i,(p,a,m,b,M) in enumerate(classes):
        for q,c,n,d,N in classes[i+1:]:
            if p==q:
                continue
            z=join(a,m,c,n)
            if z is None:
                continue
            v,lcm=z
            for t in range(1,80):
                k=v+lcm*(LO//lcm-t)
                if (k-b)%M and (k-d)%N and orbit.permits(k):
                    dct=orbit.direct(k)
                    assert dct[p][0]==dct[q][0]==3 and k<LO
                    print("Separate true overlap control",k,"p,q",p,q,"all positive depths",dct)
                    return
    raise AssertionError("no genuine overlapping odd shells")


def main():
    R,M,aux=sources()
    orbit=SignedOrbit(R,M,aux)
    join=aux["join"]
    print("Rebuilt 3257 frozen primes, 103 active rows and all 221 absolute first lifts")
    (neg,pos),stats=raw_depth_two(orbit.masks,join,LO,HI)
    assert neg+pos==TARGET
    print("Raw-row depth two",neg,pos,neg+pos,"signed recursion stats",stats)
    odd,singles,splits,closed=walk(orbit,LO,HI)
    assert sum(len(x) for x in singles.values())==35 and len(singles)==35
    assert {e:n for e,n in closed.items() if e<0}=={-4:7,-3:28}
    assert sum(closed.values())==221
    print("Branch splits",splits,"stops (negative depth denotes singleton)",closed)
    print("Established shells count physical sites / reports",len(odd),sum(map(len,odd.values())))
    blocked={k for k in odd if orbit.permits(k)}
    unresolved={k:tags for k,tags in singles.items() if k not in blocked and orbit.permits(k)}
    assert len(blocked)==76645 and len(unresolved)==30
    print("In-window overlaps shell and depth-one failure / shell and stopped singleton",
          len(set(odd)-blocked),len(set(odd)&set(singles)))
    excluded,even=set(),set()
    for k,tags in sorted(singles.items()):
        actual=orbit.direct(k)
        assert all(actual[p][0]>=e for p,e in tags)
        depth1={p for p,v in actual.items() if v[0]==1}
        assert bool(depth1)==(not orbit.permits(k))
        known={p for p,e in odd.get(k,[]) if e%2}
        assert all(actual[p][0]==e for p,e in odd.get(k,[]))
        assert {p for p,(v,digit) in actual.items() if v%2 and v>1}<=known|{p for p,_ in tags}
        if k in unresolved:
            (excluded if any(v%2 for v,digit in actual.values()) else even).add(k)
        print("Stopped singleton",k,tags,"literal positive depths",sorted(actual.items()),
              "remains in uncertainty",k in unresolved)
    assert len(excluded)==23 and len(even)==7 and excluded|even==set(unresolved)
    high=TARGET-len(blocked)
    low=high-len(unresolved)
    exact=high-len(excluded)
    assert (low,high,exact)==(1761211993409,1761211993439,1761211993416)
    left=neg-sum(k<0 for k in blocked|excluded)
    right=pos-sum(k>=0 for k in blocked|excluded)
    assert left+right==exact
    print("Literal negative and nonnegative counts",left,right)
    a=-334286176457
    b=603838264712
    assert a in even and b in excluded
    v1=verify_witness(orbit,a,1439,4,1405)
    v2=verify_witness(orbit,b,15959,3,8573)
    assert orbit.depth(1439,-a)[0]!=4
    print("Signed controls",a,v1,b,v2,"mirror valuation",orbit.depth(1439,-a)[0])

    overlap_control(orbit,join,odd)
    for k in (LO,0,HI):
        values=orbit.direct(k)
        parity=all(e%2==0 for e,digit in values.values())
        leaves,parents,pieces,_=walk(orbit,k,k)
        assert not leaves and not pieces
        assert set(parents)<= {k} and all(e>=2 for p,e in parents.get(k,[]))
        halves,_=raw_depth_two(orbit.masks,join,k,k)
        assert sum(halves)==orbit.permits(k)
        new=int(orbit.permits(k) and not any(orbit.depth(p,k)[0]%2 for p,_ in parents.get(k,[])))
        assert new==parity
        print("Signed inclusive boundary",k,"optimistic",sum(halves),"literal",new,"values",values)
    assert raw_depth_two(orbit.masks,join,1,0)[0]==(0,0)
    print("depth two",TARGET,"settled odd",len(blocked),"unresolved",len(unresolved))
    print("interval",low,high,"exact",exact)
    print("PASS: independent frozen-row wide finite literal parity")


if __name__=="__main__":
    main()
