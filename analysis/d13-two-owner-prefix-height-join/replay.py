#!/usr/bin/env python3
"""Coupled unit-prefix compatibility and attained two-axis height in D=13."""
from ast import literal_eval
from collections import Counter,defaultdict
from contextlib import redirect_stdout
from dataclasses import dataclass
from hashlib import sha256
from io import StringIO
from itertools import product
from json import loads
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from sys import argv,stderr

RETURN_SHA="4b3acc3df5702d054a1e74ed876e5998cc13d4030ff9a921dfa79e76e9f03381"
SPLIT_SHA="056f0d64d36e17190cb1a2c94721439d112fb6a4d6e32f46f78627118a4bbf53"
COMPACT_SHA="5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d"


def need(ok,label):
    if not ok:
        raise ValueError(label)


def pin(path,digest):
    data=Path(path).read_bytes()
    need(sha256(data).hexdigest()==digest,"source pin "+Path(path).name)
    return data


def exact(a,b):
    q,r=divmod(a,b)
    need(r==0,"nonliteral divisor")
    return q


def ceil(a,b):
    return -((-a)//b)


def cuts(A,S,c,height):
    W=isqrt(height-1)

    def root(T,P,scale,up):
        r=T*T+52*P
        z=isqrt(r)
        return ceil(z+(z*z!=r)-T,scale) if up else (z-T)//scale

    alo,ahi=root(-1,A,26,True),root(-W,A,26,False)
    elo,ehi=root(W,S,26*c,True),root(1,S,26*c,False)

    def test(v,T,stock,scale):
        x=v*scale
        return stock-13*x*x-T*x

    need(test(alo-1,-1,A,1)>0>=test(alo,-1,A,1)
         and test(ahi,-W,A,1)>=0>test(ahi+1,-W,A,1)
         and test(elo-1,W,S,c)>0>=test(elo,W,S,c)
         and test(ehi,1,S,c)>=0>test(ehi+1,1,S,c),"four directed endpoint seams")
    return W,(alo,ahi),(elo,ehi)


@dataclass(frozen=True,slots=True)
class Axis:
    word: int
    mask: int
    owner: int
    u: int
    v: int
    direction: int
    square: int
    H: int

    def key(self):
        return (self.owner,self.mask)


def axis_stock(D,stock,core,c,h,q,owners,box,W,side,full_audit):
    indexed=[(i,f,0) for i,f in owners]
    states,_=D["bucket_dag"](indexed,2)
    root=states[(0,1)]
    need(len(states)==1 and root.count==1<<len(owners),"literal odd independent axis inventory")
    neutral=D["Ref"](1,0)
    ledger=[]
    exposed=[]
    raw_direct=D["direct_halves"](indexed,2)[(0,1)] if full_audit else None
    for s in range(3):
        scale=core*q**s
        lo,hi=ceil(box[0],scale),box[1]//scale
        rows,live,n=D["certificate"](root,neutral,lo,hi)
        total=D["verify_certificate"](root,neutral,lo,hi,rows)
        need(sum(total.values())==root.count,"entire declared owner boundary")
        words=[(X,m) for x,_ in live for X,m in D["witnesses"](x)]
        need(len(words)==total["inside"],"exact boundary survivors")
        if full_audit:
            need(sorted(words)==sorted((X,m) for X,m in raw_direct if lo<=X<=hi),
                 "independent scalar axis-window comparison")
        headed=0
        for X,mask in words:
            u=scale*X
            if side=="minus" and (u//8)%16 not in (1,15):
                continue
            headed+=1
            v=exact(stock,u)
            x,y=c*u,h*v
            signed=y-13*x
            need((-W<=signed<=-1 if side=="minus" else 1<=signed<=W),
                 "literal signed endpoint")
            direction=(5*exact(u,13))%13 if side=="minus" else x%13
            exposed.append(Axis(X,mask,s,u,v,direction,signed*signed,169*x*x+y*y))
        ledger.append({"owner":s,"actual_stock_mass":total,"visited_boxes":n,"headed_in_axis_cut":headed})
    return exposed,ledger


def attained_join(M,P,E):
    """Attain both rectangle extrema after the signed single-axis cuts."""
    m=sorted(M,key=lambda x:x.square)
    p=sorted(P,key=lambda x:x.square)
    iM=defaultdict(list)
    iP=defaultdict(list)
    for x in m:
        iM[x.direction].append(x)
    for y in p:
        iP[y.direction].append(y)
    inside=set()
    outside=0
    visits=0
    certificates=[]

    def visit(A,B,path):
        nonlocal outside,visits
        visits+=1
        lower=A[0].square+B[0].square
        upper=A[-1].square+B[-1].square
        mass=len(A)*len(B)
        if lower>E:
            outside+=mass
            status="overheight"
        elif upper<=E:
            need(lower>0,"strict original lower height")
            inside.update((x.key(),y.key()) for x,y in product(A,B))
            status="inside"
        else:
            if len(A)>=len(B):
                i=len(A)//2
                need(i>0,"nontrivial exact split")
                visit(A[:i],B,path+"0")
                visit(A[i:],B,path+"1")
            else:
                i=len(B)//2
                visit(A,B[:i],path+"0")
                visit(A,B[i:],path+"1")
            return
        certificates.append((path,status,mass,lower,upper))

    total=0
    for k in sorted(iM.keys()&iP.keys()):
        A,B=iM[k],iP[k]
        total+=len(A)*len(B)
        visit(A,B,str(k)+"/")
    need(len(inside)+outside==total,"two-axis height frontier is complete")
    return inside,total,outside,visits,certificates


def prefix_compat(K,q,r,a,N,c,h,core,target,cache):
    raw=K["forward_pair"](q,r,N,core,a.owner,a.word)
    need(raw==(a.u%q**r,a.v%q**r),"actual coordinate forward readings")
    old=K["backward_pair"](q,r,N,core,a.owner,*raw)
    need(old is not None and a.word%q**old[0]==old[1],"two backward normalized readings")
    key=(q,r,a.owner,target%q**r)
    if key not in cache:
        cache[key]=K["trace_addresses"](q,r,N,c,h,core,a.owner,key[-1])
    gate=cache[key]
    n=gate["depth"]
    # The address from the actual word must solve both the backward and trace cylinders.
    positive=bool(gate["roots"]) and a.word%q**n in gate["roots"]
    if positive:
        need(old[1]%q**min(old[0],n)==a.word%q**min(old[0],n),"nested local cylinders agree")
    need(positive==((a.H-target)%q**r==0),
         "prefix relation differs from literal trace")
    return positive


def witness(R,A,S,N,c,h,U,x,y,W,ab,eb):
    a,b=x.u,x.v
    e,k=y.u,y.v
    d,t=c*e,h*k
    l,m,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    need(a*b==A and d*t==S and e*k==N and ab[0]<=a<=ab[1] and eb[0]<=e<=eb[1]
         and -W<=l<0<T<=W and m*m-l*l==52*A and V*V-T*T==52*S,
         "literal N/stock, both signed endpoints and square differences")
    z=(exact(3*l+2*T,26),exact(3*T-2*l,26))
    u=(z[0]+3*a,z[1]-2*a)
    v=(z[0]+2*d,z[1]+3*d)
    w=(u[0]+2*d,u[1]+3*d)
    B,G3,U_MAX=map(R.__getitem__,("B","G3","U_MAX"))
    own=exact(x.H+y.H,26)

    def signed(f,g):
        return 2*(f[0]*g[0]-f[1]*g[1]),2*(f[0]*g[1]+f[1]*g[0])

    minus,plus=signed(z,w),signed(u,v)
    need(B<own<=U_MAX and (own%64,own%3)==(27,2)
         and tuple(2*(r*r+s*s) for r,s in (z,u,v,w))==(own-B,own-G3,own+G3,own+B)
         and sum(q*q for q in minus)==own*own-B*B and sum(q*q for q in plus)==own*own-G3*G3
         and tuple(g-f for f,g in zip(minus,plus))==(24*a*d,10*a*d),"both original signed Gaussian identities")
    fixed=own==U
    need(fixed==(l*l+T*T==26*(U-B))==(m*m+V*V==26*(U+B)),"exact fixed-U corner equations")
    marked,inert=R["rows"](own)
    return {"owner_19_in_a":x.owner,"owner_17_in_e":y.owner,
            "minus_mask":x.mask,"plus_mask":y.mask,"tag":own%2**32,
            "axis_sha256":list(map(R["hexhash"],(a,b,d,t))),
            "literal_ek_N":True,"heads_and_both_norms":True,"fixed_U":fixed,
            "rows":marked,"all_42_inert":inert}


def main(paths,audit):
    ax,phase,stock,lazy,ret,compact,split=paths
    pin(ret,RETURN_SHA)
    pin(compact,COMPACT_SHA)
    pin(split,SPLIT_SHA)
    R=run_path(ret)
    raw=loads(R["bytes_pin"](ax,R["AXES_SHA"],R["AXES_BLOB"]))
    R["bytes_pin"](phase,R["PHASE_SHA"],R["PHASE_BLOB"])
    R["bytes_pin"](lazy,R["LAZY_SHA"])
    P=run_path(phase)
    K=run_path(split)
    D=run_path(lazy)
    with redirect_stdout(StringIO()):
        C=run_path(compact)
    Nstock=[int(v,16)**n for v,n in literal_eval(R["bytes_pin"](stock,R["STOCK_SHA"],R["STOCK_BLOB"]).decode("ascii"))]
    A,S,B,g,Umax=map(R.__getitem__,("A","S","B","G3","U_MAX"))
    F=P["cyclo"](15504)
    G=exact(P["cyclo"](139536),5302369)
    N=exact(S,g*F*G)
    need(C["A"]==A and prod(Nstock)*g==S and Nstock[0]==289 and Nstock[34:37:2]==[F,G]
         and K["adic"](N,17)[0]==2 and K["adic"](A,19)[0]==2
         and A%17 and N%19 and S%19==9 and K["adic"](A,13)[0]==1
         and (A//13)%13==4 and S%13==9,"independent actual prime-power owner stocks")
    obs=[]
    for i,row in enumerate(raw):
        U,L,M,T,V,d,t,a,b=P["anchor"](row,A,S,B,g)
        disc=((26*U)**2-4*169*S*S)%19
        need(disc==8 and all(x*x%19!=disc for x in range(19)),"global split-19 obstruction at pinned U")
        obs.append((U%2**32,26*U%19,disc))
        if i==0:
            source=(U,L,T,d,t,a,b)
    U,L,T,d,t,a,b=source
    c=3**19486*F
    h=3**3124*G
    e,k=exact(d,c),exact(t,h)
    need(e*k==N and c*h*N==S and a*b==A and L<0<T and a%19!=0 and b%361==0
         and K["adic"](e,17)[0]==K["adic"](k,17)[0]==1 and P["valuation"](a,2)==3,
         "actual F return with independent shared stocks")
    minus=[(i,v) for i,(v,n) in enumerate(C["atoms"][:13]) if v!=19]
    plus=[(i,Nstock[i]) for i in range(1,13)]
    need(len(minus)==len(plus)==12 and C["atoms"][2]==(19,2)
         and all(gcd(v,2*13*17*19)==1 for _,v in minus+plus),"pinned small genuine owner choices")
    for owners,f,g0 in ((minus,a,b),(plus,e,k)):
        need(all(int(f%x==0)+int(g0%x==0)==1 for _,x in owners)
             and all(gcd(x,y)==1 for i,x in owners for j,y in owners if i<j),"literal indivisible disjoint owners")
    Cminus=exact(a,prod(x for _,x in minus if a%x==0))
    Cplus=exact(e,17*prod(x for _,x in plus if e%x==0))
    exact(A,19**2*Cminus*prod(x for _,x in minus))
    exact(N,17**2*Cplus*prod(x for _,x in plus))
    dyadic_plus={(169*r*r+(S%128*pow(r,-1,128))**2)%128 for r in range(1,128,2)}
    minus_quotient=exact(A,8)%128
    need(dyadic_plus=={26} and all(
         ((169*(8*r)**2+(minus_quotient*pow(r,-1,128))**2+26-26*27)%128==0)
           == (r%16 in (1,15)) for r in range(1,128,2)), "exact native dyadic head predicate")
    H=26*(Umax-B)
    W,ab,eb=cuts(A,S,c,H)
    M,ml=axis_stock(D,A,Cminus,1,1,19,minus,ab,W,"minus",audit)
    P0,pl=axis_stock(D,N,Cplus,c,h,17,plus,eb,W,"plus",audit)
    good,root,fails,visits,certificate=attained_join(M,P0,H)
    orig={(x.key(),y.key()) for x,y in product(M,P0) if x.direction==y.direction
          and x.square+y.square<=H}
    need(good==orig and (len(M),len(P0),root,len(good),fails)==(6,121,64,53,11),
         "native stock pair grid and exact coupled height")
    cache={}
    hist=Counter()
    leads={}
    for x,y in product(M,P0):
        if x.direction!=y.direction:
            continue
        t17=prefix_compat(K,17,2,y,N,c,h,Cplus,26*U-x.H,cache)
        t19=prefix_compat(K,19,2,x,A,1,1,Cminus,26*U-y.H,cache)
        need((t17 and t19)==((x.H+y.H-26*U)%(17**2*19**2)==0),
             "literal joint trace equals the CRT conjunction")
        pair=x.key(),y.key()
        height=pair in good
        hist[(t17,t19,height)]+=1
        if height and ((t17 or t19) or (x.owner==y.owner==1)):
            tag=(t17,t19,"double_split" if x.owner==y.owner==1 else "other")
            leads.setdefault(tag,(x,y))
    expected={(False,False,False):9,(False,False,True):50,
              (True,False,True):1,(True,False,False):1,
              (False,True,True):1,(False,True,False):1,(True,True,True):1}
    need(hist==expected,"joint local compatibility versus separate gates")
    controls=[]
    for (u,v,shape),(x,y) in sorted(leads.items()):
        w=witness(R,A,S,N,c,h,U,x,y,W,ab,eb)
        w["target_trace_17_19"]=[u,v]
        w["trace_defects_17_squared_19_squared"]=[(x.H+y.H-26*U)%q**2 for q in (17,19)]
        own=exact(x.H+y.H,26)
        own_both=(prefix_compat(K,17,3,y,N,c,h,Cplus,26*own-x.H,cache)
                  and prefix_compat(K,19,3,x,A,1,1,Cminus,26*own-y.H,cache))
        need(own_both and w["fixed_U"]==(u and v),"actual own-U simultaneous addresses")
        if shape=="double_split":
            need(x.owner==y.owner==1 and not any((u,v)) and not w["fixed_U"],
                 "literal positive double-split control at its other receiver")
            need(K["adic"](y.u,17)[0]==K["adic"](y.v,17)[0]==K["adic"](x.u,19)[0]==K["adic"](x.v,19)[0]==1,
                 "authentic two split exponents")
        controls.append(w)
    if audit:
        print("AUDIT_DUAL_OWNER_SIGNED_AXES_AGREE",file=stderr)
    certsha=sha256(R["canon"]([[path,code,n,R["hexhash"](lo),R["hexhash"](hi)]
                              for path,code,n,lo,hi in certificate])).hexdigest()
    print(R["canon"]({"scope":{"tag":1694572635,"F_tau":3124,"actual_stock_choices":9*2**24,
                              "minus_indices":[i for i,x in minus],"plus_indices":[i for i,x in plus]},
          "split19_discriminants":obs,"axis_cut_sha256":[list(map(R["hexhash"],box)) for box in (ab,eb)],
          "axis_ledgers":[ml,pl],"joint_height":[root,len(good),fails,visits],
          "coupled_height_certificate_sha256":certsha,
          "pair_histogram":[[*row,n] for row,n in sorted(hist.items())],
          "actual_controls":controls,"N_sha256":R["hexhash"](N)}).decode("ascii"))


if __name__=="__main__":
    args=argv[1:]
    audit=args[:1]==["--audit"]
    if audit:
        args=args[1:]
    if len(args)!=7:
        raise SystemExit("usage: replay.py [--audit] AXES PHASE STOCK LAZY RETURN MINUS_STOCK SPLIT")
    main(args,audit)
