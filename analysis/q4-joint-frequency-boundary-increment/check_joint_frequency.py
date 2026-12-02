"""Exact hard endpoint, opposite-frequency and branch boundary controls."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from runpy import run_path
import sys

ROOT=Path(__file__).resolve().parent.parent
TWO=ROOT/"q4-two-atom-average-increment"/"check_two_atoms.py"
SIM=ROOT/"q4-simultaneous-stripe-increment"/"check_simultaneous_stripe.py"


def cyclotomic(counts,p,k):
    step=p**(k-1)
    out=defaultdict(int)
    for e,c in counts.items():
        if e<(p-1)*step:
            out[e]+=c
        else:
            for j in range(p-1):
                out[e%step+j*step]-=c
    return {e:c for e,c in out.items() if c}


def inv_phase(x,n,c,d):
    if gcd(x*(x-d),n)>1:
        return None
    return (c*(pow(x-d,-1,n)-pow(x,-1,n)))%n


def check_complete_inversion(p,k,c,d,offset,interval):
    n=p**k
    values={x:f for x in range(n) if (f:=inv_phase(x,n,c,d)) is not None}
    transforms=[Counter((f-a*x)%n for x,f in values.items()) for a in range(n)]
    for v in interval:
        x=(offset-v)%n
        exact=Counter()
        for a,poly in enumerate(transforms):
            for e,w in poly.items():
                exact[(e+a*x)%n]+=w
        expected={values[x]:n} if x in values else {}
        assert cyclotomic(exact,p,k)==cyclotomic(expected,p,k)


def hard(lo,hi):
    return range(lo.__ceil__(),hi.__floor__()+1)


def check_literal_cut():
    m,mp,h,k=5,7,1,1
    dv,dr=h*m,k*mp
    dj=dv-dr
    I=hard(F(-5,2),F(121,5))
    J=hard(F(17,3),F(243,17))
    original={(r+j,r) for r in I for j in J}
    overlap={(v,r) for v,r in original if (v+dv,r+dr) in original}
    ir=range(max(I.start,I.start-dr),min(I.stop,I.stop-dr))
    js=range(max(J.start,J.start-dj),min(J.stop,J.stop-dj))
    iv=range(ir.start+js.start,ir.stop+js.stop-1)
    assert overlap=={(r+j,r) for r in ir for j in js} and overlap
    check_complete_inversion(5,2,3,dv,41,iv)
    check_complete_inversion(7,2,-2,dr,-19,ir)

    n,np,offset,offsetp=25,49,41,-19
    theta=F(53,77)
    a,b=3,11
    actual,regrouped=Counter(),Counter()
    wrap=2*(len(ir)+len(js))+1
    for v,r in overlap:
        fx=inv_phase(offset-v,n,3,dv)
        gy=inv_phase(offsetp-r,np,-2,dr)
        if fx is not None and gy is not None:
            actual[(F(fx,n)+F(gy,np)+theta)%1]+=1
    for v in iv:
        for r in ir:
            for j in js:
                if (v-r-j)%wrap:
                    continue
                assert v-r-j==0
                x,y=offset-v,offsetp-r
                fx,gy=inv_phase(x,n,3,dv),inv_phase(y,np,-2,dr)
                if fx is None or gy is None:
                    continue
                mode=F(fx-a*x,n)+F(gy-b*y,np)
                external=F(a*offset,n)+F(b*offsetp,np)
                hard_twists=(theta-F(a,n))*v+(-theta-F(b,np))*r-theta*j
                regrouped[(mode+external+hard_twists+theta)%1]+=1
    assert actual==regrouped and actual
    for r in ir:
        assert {v for v,rr in overlap if rr==r}=={r+j for j in js}
        assert len(js)<=len(J)


def check_central_grid():
    # Two singleton eligible frequency classes on coprime complete moduli.
    # The cone proves that their literal-kernel contribution is Omega(B/T).
    T,B=1000,10
    n,np=T,T+1
    a,b=1,-1
    I=hard(F(-14,3),F(2987,3))
    Ip=hard(F(31,4),F(4032,4))
    J=hard(F(16,3),F(47,3))
    assert (len(I),len(Ip),len(J))==(T,np,B)
    v=-F(a,n)
    half=F(1,100*T)
    for t in (v-half,v+half):
        assert (len(I)-1)*abs(t+F(a,n))<F(1,12)
        assert (len(Ip)-1)*abs(-t+F(b,np))<F(1,12)
        assert (len(J)-1)*abs(t)<F(1,12)
    # After dephasing by the literal starting integers each magnitude is
    # at least half its length on the whole interval of width 2*half.
    assert 2*half*len(I)*len(Ip)*len(J)/(8*n*np)==F(B,400*T)


def check_boundary_ledger():
    # The fixed-mode isolated branch really can have one pair, while the
    # displacement-only counts have no extra row for nonzero multiples.
    H,m,mp,B,D,Dp,q,qp=40,5,11,20,29,13,49,361
    h0,k0=29,13
    old={(h,k) for h in range(-H,H+1) for k in range(-H,H+1)
         if h and k and h%(D*q)==h0 and k%(Dp*qp)==k0 and abs(h*m-k*mp)<=B}
    assert old=={(h0,k0)}
    assert F(H*B,m*D*Dp*q*qp)<1
    displacements={(h,k) for h in range(-H,H+1) for k in range(-H,H+1)
                   if h and k and h%D==0 and k%Dp==0 and abs(h*m-k*mp)<=B}
    assert old<=displacements and len(displacements)<=2*(H//D)*(1+2*B//(mp*Dp))
    T,P,M,J=F(4,5),F(47,80),F(3,8),F(57,80)
    Hx,Lx=T-M,J-M
    assert T/2-Lx==F(1,16)       # old abstract double-isolated loss
    assert T/2-Hx==-F(1,40)      # new full bound is harmless
    assert T/4-Lx/2==F(1,32)     # old axis isolated loss
    assert T/4-Hx/2==-F(1,80)    # short-axis frequency average
    assert 2*P-T-J/2==F(3,160)


def check_local():
    check_literal_cut()
    check_central_grid()
    check_boundary_ledger()
    print("exact hard cuts, opposite complete phases, isolated rows and central frequency term passed",flush=True)


def critical_index(atom_list,side,m,n,cc,h):
    result,mod=0,1
    depth_product=1
    for s,p in atom_list:
        if s!=side:
            continue
        W=p**3
        assert n%W==0 and n%(p*W)
        z=next(z for z in range(2,p) if z**3%p==1)
        q=p
        for _ in range(2):
            z=next(z+j*q for j in range(p) if (z+j*q)**3%(p*q)==1)
            q*=p
        local=cc*pow(n//W,-1,W)%W
        kap=local*(z-1)**3*pow(m,-2,W)%W
        target=kap*pow(h,-2,W)%W
        a=-target*(n//W)%W
        result+=mod*((a-result)*pow(mod,-1,W)%W)
        mod*=W
        depth_product*=p*p
        assert (-result*pow(n//W,-1,W)*h*h-kap)%(p*p)==0
    assert n%depth_product==0
    return result,depth_product


def native_frequency(phase,layer,atoms,h,k,m,n,mp,np,cp,cm,R,J,r,j,z,shifts,
                     t,tp,S1,S2,tau,taub,i1,i2,s,old_delta):
    dv,dr=h*m,k*mp
    dj=dv-dr
    rlo,rhi=max(1,1-dr),min(R,R-dr)
    jlo,jhi=max(1,1-dj),min(J,J-dj)
    assert rlo<=r<=rhi and jlo<=j<=jhi
    x,y=shifts[0]+z-r-j,shifts[1]+z-r
    c,cc=cp*pow(m,-1,n),cm*pow(mp,-1,np)
    raw=F(inv_phase(x,n,c,dv),n)+F(inv_phase(y,np,cc,dr),np)
    exact_linear=(F(-t,S1)+F(i1*tau,s))*dv+(F(tp,S2)-F(i2*taub,s))*dr
    assert (old_delta-raw-exact_linear).denominator==1
    a,q=critical_index(atoms,0,m,n,c,1) if h else (0,1)
    b,qp=critical_index(atoms,1,mp,np,cc,1) if k else (0,1)
    theta=F(53,77) if h and k else F(0)
    mode=raw-F(a*x,n)-F(b*y,np)
    external=F(a*(shifts[0]+z),n)+F(b*(shifts[1]+z),np)
    real_cut=(theta-F(a,n))*(r+j)+(-theta-F(b,np))*r-theta*j
    assert (mode+external+real_cut+exact_linear-old_delta).denominator==1
    if not k:
        # The *actual* active v interval at fixed r has B-scale, even
        # if the union of v-intervals has T-scale.
        vlo,vhi=r+jlo,r+jhi
        assert vlo<=r+j<=vhi and vhi-vlo+1<=J
    if not h:
        rfirst,rlast=max(rlo,r+j-jhi),min(rhi,r+j-jlo)
        assert rfirst<=r<=rlast and rlast-rfirst+1<=J
    if h and k and z <= 0:
        print(phase,layer,"joint complete-frequency classes",q,qp,
              "with exact endpoint phases and both opposite twists passed",flush=True)


class PatchedSource:
    def __init__(self,path,text):
        self.path=path
        self.text=text

    def read_text(self):
        return self.text

    def __str__(self):
        return str(self.path)


def replay_native(same_side):
    prev=run_path(str(TWO))
    replay=prev["replay_native"]
    native=prev["native_joint"]
    source=SIM.read_text()
    marker="                assert at(l2,0,0)==at(l1,0,0) and at(r2,1,0)==at(r1,1,0)"
    assert source.count(marker)==1
    injection=(
        "\n                if (h,k) in ((1,1),(1,0),(0,1)):\n"
        "                    delta_phase = at(l2,0,1)-at(l1,0,1)+at(r2,1,1)-at(r1,1,1)\\\n"
        "                        +(F(-t,S1)+F(iq1*tau,s))*(h*m)+(F(tp,S2)-F(iq2*taub,s))*dr\n"
        "                    native_joint('frequency',phase,(e,f),atoms,h,k,m,n,mp,np,cp,cm,\n"
        "                                 R,J,r,j,z,shifts,t,tp,S1,S2,tau,taub,iq1,iq2,s,delta_phase)"
    )
    source=source.replace(marker,marker+injection)

    def dispatch(*args):
        if args[0]=="frequency":
            return native_frequency(*args[1:])
        return native(*args)

    replay.__globals__["SHIFT"]=PatchedSource(SIM,source)
    replay.__globals__["native_joint"]=dispatch
    replay(same_side)


if __name__=="__main__":
    assert sys.argv[1:] in ([],["--local-only"],["--same-side"])
    check_local()
    if "--local-only" not in sys.argv:
        replay_native("--same-side" in sys.argv)
