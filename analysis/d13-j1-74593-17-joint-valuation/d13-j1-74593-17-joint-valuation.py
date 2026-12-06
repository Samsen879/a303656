#!/usr/bin/env python3
"""
Joint simple-root square valuation density and exact finite AP counts.

Native transfer to the shallow signed key (74593,17). Run from the
existing replay directory with INPUTS PR3158 PR3285_PROOF PR3038_REPLAY.
The predecessor (1649,17) theorem and its result are read-only dependencies.

On a ball B of depth t>=1 where each primitive polynomial has a simple
root, factor f_i(x)=(x-alpha_i)*w_i(x) over Z_p. The w_i are units with
constant leading character chi(f_i'(alpha_i)). After p^c_i content is
restored, the square test is c_i+v_p(x-alpha_i) even and the product
of that leading character with chi(ac(x-alpha_i)) equal to +1.
An exact zero is a square regardless of parity.

For coincident roots, distinct required parities or leading characters
leave only the common exact zero. Otherwise a single-root tail suffices.
For distinct roots let h=v_p(beta-alpha)>=t and lambda=ac(beta-alpha).
At depth k<h both valuations and both leading digits coincide.
At depth h write x=alpha+p^h*z. Outside z=0,lambda both valuations
are h, and the leading characters are chi(z),chi(z-lambda).
The number of z with characters (a,b) is
 (p-2-a*chi(lambda)-b*chi(-lambda)-a*b)/4.
This uses sum chi(z*(z-lambda))=-1, by completing the square and
counting (X-Y)*(X+Y)=(lambda/2)^2. On z=0 the second valuation
freezes at h and character chi(-lambda); on z=lambda the first
freezes at h and chi(lambda). The remaining root is a simple tail.

For any finite list of such roots, split the common p-adic prefix at
the first differing digit. Each branch freezes the distances to
every other child and keeps only the roots in that branch. Coincident
roots test parity/leading-character agreement; equality is evaluated
literally. On finite APs each cylinder is intersected by exact CRT,
with inclusive endpoints. The finite counter used here is the
independent content-normalizing recursion in the pinned predecessor.
"""
import json
import sys
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

KEY=(74593,17)
D=279072
PREV_PY="a2c34c2a509987492d7425918fae7a60ca2705ee1e587cab3f2d5e749ac299a5"
PREV_OUT="e2433f064d96b8d025755ca3b417545618970f7c9d6bb56de027e6f7d450db03"
ATLAS_SHA="5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99"
TILE_SHA="8b30122e6ad534670baffa06243a1488f8932cb55ab9ff4d18afe4db5bd99835"

def need(ok,msg):
    if not ok:
        raise ValueError(msg)

def canonical(v):
    return (json.dumps(v,sort_keys=True,separators=(",",":"))+"\n").encode()

def pin(path,h):
    data=path.read_bytes()
    need(sha256(data).hexdigest()==h,f"unexpected pinned bytes {path}")
    return data

def chi(x,p):
    a=pow(x%p,(p-1)//2,p)
    return -1 if a==p-1 else a

def vp(x,p):
    need(x!=0,"zero must be evaluated separately")
    i=0
    while x%p==0:
        x//=p
        i+=1
    return i

def single_tail(p,offset):
    return Fraction(1 if offset%2 else p,2*(p+1))

def pair_channels(p,lam,a,b):
    n=p-2-a*chi(lam,p)-b*chi(-lam,p)-a*b
    need(lam%p!=0 and n%4==0,"invalid first divergent digit")
    return n//4

def joint_density(p,t,h,lam,a,b,c1=0,c2=0):
    need(p%2 and p>2 and t>=1 and a in (-1,1) and b in (-1,1),
         "invalid simple-root density parameters")
    agrees=(c1-c2)%2==0 and a==b
    if h is None:
        return single_tail(p,t+c1) if agrees else Fraction(0)
    need(h>=t and lam%p,"divergence outside common ball")
    value=Fraction(0)
    k=t+((t+c1)%2)
    if agrees and k<h:
        n=(h-1-k)//2+1
        value=Fraction(p-1,2*p**(k-t+1))*(1-Fraction(1,p**(2*n)))/(1-Fraction(1,p*p))
    head=Fraction(1,p**(h+1-t))
    ok1=(h+c1)%2==0
    ok2=(h+c2)%2==0
    if ok1 and ok2:
        value+=head*pair_channels(p,lam,a,b)
    if ok2 and chi(-lam,p)==b:
        value+=head*single_tail(p,h+1+c1)
    if ok1 and chi(lam,p)==a:
        value+=head*single_tail(p,h+1+c2)
    return value

def signed_conditional(sq,polys,p,a,d,L,U,r,t):
    # The aggregate local counter is independent of the closed density.
    d=abs(d)
    need(d>0,"zero physical stride")
    m=p**t
    g=gcd(d,m)
    if (a-r)%g:
        return 0
    q=m//g
    j=((r-a)//g)*pow(d//g,-1,q)%q
    return sq(polys,p,a+d*j,d*q,L,U)

def controls(mod):
    n=0
    enclosures=0
    for p in (3,5,7):
        for lam in range(1,p):
            for a in (-1,1):
                for b in (-1,1):
                    count=sum(chi(z,p)==a and chi(z-lam,p)==b for z in range(p))
                    need(count==pair_channels(p,lam,a,b),"character-channel count differs")
                    n+=1
        t=1
        d=next(x for x in range(2,p) if chi(x,p)==-1)
        length=p**4
        modulus=p*length
        sq={j*j%modulus for j in range(modulus)}
        for h in (None,1,2,3):
            beta=0 if h is None else p**h
            for c1,c2,scale in ((0,0,1),(1,0,1),(0,1,d),(0,0,-1),(1,1,1),(2,1,-1)):
                a,b=1,chi(scale,p)
                theorem=joint_density(p,t,h,1,a,b,c1,c2)
                certain,possible=0,0
                for i in range(length):
                    x=p*i
                    y,z=p**c1*x%modulus,p**c2*scale*(x-beta)%modulus
                    if y in sq and z in sq:
                        possible+=1
                        certain+=bool(y and z)
                need(Fraction(certain,length)<=theorem<=Fraction(possible,length),
                     "independent finite precision density enclosure")
                enclosures+=1
    f=[(0,1),(0,2)]
    sq=mod["square_count"]
    # Coincident incompatible simple roots retain their literal zero at
    # an inclusive first or last endpoint, even though density is zero.
    need(joint_density(3,1,None,1,1,-1)==0 and
         signed_conditional(sq,f,3,0,-3,-18,0,0,1)==1 and
         signed_conditional(sq,f,3,0,3,0,18,0,1)==1 and
         signed_conditional(sq,f,3,0,3,3,18,0,1)==0 and
         signed_conditional(sq,f,3,0,3,0,0,0,1)==1 and
         signed_conditional(sq,f,3,0,3,0,0,1,1)==0 and
         joint_density(3,1,1,1,1,1)==0 and
         joint_density(3,1,2,1,1,1)==Fraction(1,72),
         "exact integer-zero or divergence control")
    return dict(character_channel_checks=n,density_enclosures=enclosures,
                inclusive_zero_first=True,inclusive_zero_last=True)

def native(args,root):
    p=41
    old_py=root/"d13-j1-1649-17-square-density.py"
    pin(old_py,PREV_PY)
    old_out=json.loads(pin(root/"d13-j1-1649-17-square-density-receipt.json",PREV_OUT))
    atlas=json.loads(pin(root/"d13-j1-owner31-projection-atlas-receipt.json",ATLAS_SHA))
    tile=json.loads(pin(root/"d13-j1-owner31-55969-17-tile-receipt.json",TILE_SHA))
    mod=run_path(str(old_py))
    inputs,base,floor,receiver=args
    stock,orig,old,live,_=mod["recover"](inputs,base,floor,KEY)
    g,H,N,A,C,tags=mod["native_receiver"](inputs,receiver)
    need(tuple(old_out["key"])!=(KEY) and old_out["signed_keys_open"]==45 and
         atlas["receiver"]==tags[0]==old_out["receiver"] and tile["gcd"]==1
         and old==live and [(z,r) for z,r,*_ in live]==[(1,(31,)),(1,(31,31))],
         "original signed scope or current ledger differs")
    target=next(v for v in tile["applied"] if tuple(v["key"])==KEY)
    need(target["direct"]==0 and target["companion_extra"]==656423
         and target["cleared_classes"]==[] and 62017 not in target["classes_left"],
         "independent existing stock-floor result differs")
    F,B=orig["original_denominator"],orig["source_floor"]
    EL,EU=orig["original_height"]
    E=F*KEY[0]
    Q=mod["exact"](N,E)
    _,_,L,U,D=live[0]
    need(live[0][2:]==live[1][2:] and E*L<=E*U and
         EL<=E*L<=E*U<=EU and E*L%32==17 and (U-L)%D==0
         and E*D%41 and E%3 and B>41 and F*B**3>EU and E<EL
         and gcd(mod["exact"](Q,stock[31]),stock[31])==1 and
         g*N>13*H*EU**2 and (g*N-13*H*EL**2)**2<C*EL**2,
         "signed height, exact order-stock quotient, or multiplication cap")
    G,J=g*N,13*H
    CC=(C,C+52*A)
    pol=[(-G**2,0,c+2*G*J,0,-J**2) for c in CC]
    value=mod["value"]
    cnt=mod["congruence_count"]
    bands=[]
    good=[]
    low,high,step=E*L,E*U,E*D
    for e in range(1,p):
        scores=[chi(value(t,e,p),p) for t in pol]
        if all(v==1 for v in scores):
            good.append(e)
        elif scores==[0,0]:
            d=2*e*(C+2*G*J-2*J*J*e*e)%p
            need(d!=0 and d==2*e*(CC[1]+2*G*J-2*J*J*e*e)%p,
                 "shared root not simple")
            lifted=[e+p*(-(value(t,e,p*p)//p)*pow(d,-1,p)%p) for t in pol]
            need(all(value(t,r,p*p)==0 for t,r in zip(pol,lifted)) and
                 vp(lifted[1]-lifted[0],p)==1,"wrong first divergent digit")
            lam=(lifted[1]-lifted[0])//p%p
            need(joint_density(p,1,1,lam,chi(d,p),chi(d,p))==0,
                 "odd common-root divergence should exclude entire class")
            mul=(e-low)*pow(step,-1,p)%p
            terms=cnt(low,step,low,high,e,p)
            first_u=L+D*mul
            last_u=first_u+(terms-1)*p*D
            need(terms>0 and L<=first_u<=last_u<=U and
                 first_u-p*D<L and last_u+p*D>U and
                 (E*first_u)%p==(E*last_u)%p==e,
                 "original signed inclusive endpoints")
            bands.append(dict(e_mod41=e,u_mod41=e*pow(E,-1,p)%p,
                derivative=d,roots_mod1681=lifted,first_divergent_digit=lam,
                first_u=first_u,last_u=last_u,step=p*D,removed=terms))
        else:
            need(any(v<0 for v in scores),"unclassified native local branch")
    need([w["e_mod41"] for w in bands]==[1,19,22,40] and len(good)==20
         and vp(52*A,p)==1 and all(chi(value(t,0,p),p)==1 for t in pol),
         "41-adic native classification")
    kept=sum(cnt(low,step,low,high,r,p) for r in good)
    removed=sum(v["removed"] for v in bands)
    true=mod["square_count"](pol,p,low,step,low,high)-cnt(low,step,low,high,0,p)
    need(true==kept,"generic exact joint count differs from divergence classification")

    # At 3 use u rather than e. Equal roots mod 3 first diverge at
    # v_3(52*A), since their difference has this valuation times a unit
    # and both derivatives at the roots are units.
    GG,JJ=g*Q,13*H*E
    pol3=[(-GG**2,0,c+2*GG*JJ,0,-JJ**2) for c in CC]
    r=L%3
    need(g==3**22610,"original 3-adic anchor scale")
    depth=22610+vp(52*mod["exact"](A,g),3)
    d=2*r*(C+2*GG*JJ-2*JJ*JJ*r*r)%3
    need(r in (1,2) and depth==22610 and d and
         all(value(t,r,3)==0 for t in pol3) and
         d==2*r*(CC[1]+2*GG*JJ-2*JJ*JJ*r*r)%3 and D%27==0 and
         all(value(t,L,27)==9 for t in pol3),
         "actual 3-adic simple root or native band exact phase")
    a=chi(d,3)
    f=Fraction(1,8)-Fraction(1,3**depth)
    need(all(joint_density(3,1,depth,lam,a,a)==f for lam in (1,2)),
         "deep even-divergence closed formula")
    return dict(key=KEY,j=1,state=1,receiver=tags[0],anchors=tags,
        signed_u_band=[L,U,D],owner_shapes=[[31],[31,31]],
        p41=dict(coarse_unit_residue_count=24,exact_unit_residue_count=20,
                 unit_density="1/2",coarse_addresses=kept+removed,
                 exact_local_addresses=kept,newly_removed_addresses=removed,
                 common_root_classes=bands),
        p3=dict(common_root_class=r,first_divergence=depth,
                conditional_density="1/8 - 3^(-22610)",
                actual_signed_band_both_square_mod27=True),
        tests=controls(mod),whole_key_excluded=False,signed_keys_open=45)

if __name__=="__main__":
    need(len(sys.argv)==5,"see replay docstring")
    root=Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    print(canonical(native(tuple(map(Path,sys.argv[1:])),root)).decode(),end="")
