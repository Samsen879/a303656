#!/usr/bin/env python3
"""Owner-31 Kummer support, selective norm, and joint-square certificate."""
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import sys

FORCED="d13-j1-forced-cofactor-support/"
CAP="d13-j1-singleton-stock-capacity/"
ATLAS="d13-j1-111361-17-cross-owner-order.py"
GATES="d13-j1-joined-floor-square/replay.py"
PINS={
    FORCED+"receipt.json":"702f7c202628f0be2510c989b28d812054df3688cb6fd4c01beaa9ef8bf00cc2",
    FORCED+"replay.py":"c445b197cbeb2b5aeb2cdaea6a4fb693c964055e9e3f1fc58b182c6c9173d949",
    CAP+"replay.py":"379d5bc5cbef5d16ff4ef5c58cb3aafe82145db1ffb82ad9e0c605515be251ee",
    ATLAS:"63da0f66901482121db6b03b020d758260c7e66e4cd7a7dc176ff7184c7cc04a",
    GATES:"c7421a3aba0bb1d576bccf077d257f26b117511f602914583e3af1ee023d69e2",
}
DEGREE=17
RAW_LOW=149873
SHORT=(-4,1,8,2,6,-9,3,-3,4,2,-1,-1,3,2,2,5,1)
KEY=(633313,17)


def need(value,why):
    if not value:
        raise ValueError(why)


def pin(root,name):
    data=(root/name).read_bytes()
    need(sha256(data).hexdigest()==PINS[name],f"wrong dependency {name}")
    return data


def hnum(x):
    return sha256(format(x,"x").encode()).hexdigest()


class Algebra:
    """Exact operations in (Z/m)[X]/(X^17-3)."""
    def __init__(self, modulus, polymul):
        need(gcd(modulus,prod(range(1,18)))==1,"trace denominators are not units")
        self.m=modulus
        self.polymul=polymul
        self.one=[1]+[0]*16
        self.x=[0,1]+[0]*15

    def add(self,a,b):
        return [(x+y)%self.m for x,y in zip(a,b,strict=True)]

    def scale(self,a,b):
        return [x*b%self.m for x in a]

    def mul(self,a,b):
        v=self.polymul(a,b,self.m)
        return [(v[i]+3*v[i+17])%self.m for i in range(16)]+[v[16]]

    def power(self,a,n):
        b=self.one
        for bit in f"{n:b}":
            b=self.mul(b,b)
            if bit=="1":
                b=self.mul(b,a)
        return b

    def norm(self,a):
        # The trace of multiplication by f is 17 times its constant coefficient.
        p=self.one
        traces=[]
        for _ in range(17):
            p=self.mul(p,a)
            traces.append(17*p[0]%self.m)
        coefficients=[1]
        for k in range(1,18):
            total=sum(coefficients[k-i]*traces[i-1] for i in range(1,k+1))
            coefficients.append(-total*pow(k,-1,self.m)%self.m)
        return -coefficients[-1]%self.m

    def beta(self,b,zeta):
        h=(3-b**17)%self.m
        need(gcd(h,self.m)==1,"nonunit norm-one denominator")
        inv=pow(h,-1,self.m)
        series=[pow(zeta,i,self.m)*pow(b,16-i,self.m)*inv%self.m for i in range(17)]
        linear=[-b%self.m,1]+[0]*15
        denominator=[-b%self.m,zeta]+[0]*15
        need(self.mul(series,denominator)==self.one,"explicit inverse identity")
        ratio=self.mul(linear,series)
        need(self.norm(ratio)==1,"wrong norm-one ratio")
        return ratio

    def square_residual(self,f):
        p=self.add(f,self.one)
        return self.add(self.mul(p,p),self.scale(self.one,-1))

    def joint(self,f,g):
        h=self.m
        for j in range(18):
            h=gcd(h,self.norm(self.add(f,self.scale(g,j))))
        return h


def sat(m,d):
    return gcd(m,pow(d,m.bit_length(),m))


def support(R,f):
    raw=gcd(R.m,R.norm(f))
    content=gcd(R.m,*f)
    total,full=sat(R.m,raw),sat(R.m,content)
    need(total%full==0,"content must have norm support")
    return dict(norm_gcd=raw,content_gcd=content,saturated=total,
                partial_component=total//full)


def eval_poly(f,x,m):
    answer=0
    for c in reversed(f):
        answer=(answer*x+c)%m
    return answer


def determinant(f):
    """Independent integer Bareiss determinant of multiplication by f."""
    a=[[0]*17 for _ in range(17)]
    for j in range(17):
        for i,c in enumerate(f):
            k=i+j
            a[k%17][j]=c*(1 if k<17 else 3)
    previous,sign=1,1
    for k in range(16):
        pivot=next((i for i in range(k,17) if a[i][k]),None)
        if pivot is None:
            return 0
        if pivot!=k:
            a[k],a[pivot]=a[pivot],a[k]
            sign=-sign
        value=a[k][k]
        for i in range(k+1,17):
            for j in range(k+1,17):
                num=a[i][j]*value-a[i][k]*a[k][j]
                a[i][j],rem=divmod(num,previous)
                need(rem==0,"nonexact Bareiss division")
            a[i][k]=0
        previous=value
    return sign*a[-1][-1]


def positive_controls(R, beta_exp, M, q, root, z):
    # CRT augmentation affects only the control fields. It leaves the actual
    # stock and the actual removed low-class prime as separate factors.
    raw=M*RAW_LOW
    m2=q**9
    base=pow(3,304,raw)
    z2=pow(z,q**8,m2)
    mix=base+raw*((z2-base)*pow(raw,-1,m2)%m2)
    aug=Algebra(raw*m2,R.polymul)
    need(pow(mix,17,aug.m)==1 and gcd(aug.m,mix-1)==1,
         "CRT primitive root lift")
    f=aug.add(aug.power(aug.beta(1,mix),beta_exp),aug.scale(aug.one,-1))
    partial=support(aug,f)
    # Cross-check the exact q-adic valuation on all 17 roots modulo q squared.
    p2=q*q
    zr=pow(z,q,p2)
    delta=((pow(root,17,p2)-3)//q)*pow(17*pow(root,16,q),-1,q)%q
    hroot=(root-q*delta)%p2
    need(pow(hroot,17,p2)==3,"incorrect Hensel root")
    local=[eval_poly(f,hroot*pow(zr,j,p2)%p2,p2) for j in range(17)]
    count=sum(t%q==0 for t in local)
    need(all(t!=0 for t in local) and count==7 and
         partial==dict(norm_gcd=q**7,content_gcd=1,saturated=m2,partial_component=m2),
         "partial component or saturation control")
    full=support(aug,aug.add(aug.power(aug.beta(1,mix),2*beta_exp),aug.scale(aug.one,-1)))
    need(full["saturated"]==m2 and full["content_gcd"]%q==0
         and full["partial_component"]==1,"all-components high control")

    qring=Algebra(q,R.polymul)
    fminus=qring.square_residual([c%q for c in SHORT])
    shifted=[c*pow(z,i,q)%q for i,c in enumerate(SHORT)]
    fplus=qring.square_residual(shifted)
    bad=qring.joint(fminus,fplus)
    good=qring.joint(fminus,qring.square_residual(qring.scale(SHORT,2)))
    rr=[root*pow(z,i,q)%q for i in range(17)]
    slots=[[i for i,r in enumerate(rr) if eval_poly(v,r,q)==0]
           for v in (fminus,fplus)]
    need(slots==[[0],[16]] and gcd(q,qring.norm(fminus))==gcd(q,qring.norm(fplus))==q
         and bad==1 and good==q,"separate-resultant false joint hit")
    return dict(partial=partial,full=full,q_norm_valuation=count,
                separate_square_roots=slots,joint_disjoint=bad,joint_shared=good)


def run(root):
    previous=loads(pin(root,FORCED+"receipt.json"))
    for name in (FORCED+"replay.py",CAP+"replay.py",ATLAS,GATES):
        pin(root,name)
    forced=run_path(str(root/(FORCED+"replay.py")))
    engine=run_path(str(root/(CAP+"replay.py")))
    atlas=run_path(str(root/ATLAS))
    gates=run_path(str(root/GATES))
    inputs=root/"D13_j9_mixed1268081_sparse_work"
    native=atlas["native_receiver"](inputs,root/"D13_j9_951473_two_gates/replay.py")
    stock,archived,_,live,_=atlas["recover"](
        inputs,root/"D13_qp3_lower_phase_transfer",root/"d13-owner33-global-floor-pub/PROOF.md",KEY)
    M=stock[31]
    F,B=archived["original_denominator"],archived["source_floor"]
    EL,EU=archived["original_height"]
    g,H,N,A,C,tags=native
    E=F*KEY[0]
    lane=previous["native_p_interval"]
    L,U,r,d=lane
    q=previous["projected_cofactor"]["q"]
    root17=previous["projected_cofactor"]["root17"]
    pos=previous["cofactor_lane"]
    need(tags==previous["anchors"]==[1694572635,337744603] and
         previous["signed_keys_open"]==44 and tuple(previous["key"])==KEY and
         hnum(M)==previous["stock_sha256"] and M.bit_length()==3635 and B>17 and
         F*B**3>EU and atlas["exact"](N,E)%M==0 and EL<=E*L<=E*U<=EU and
         (E*L)%32==(E*U)%32==17 and r%289==188 and d==4744224 and
         g*N>13*H*EU**2 and (g*N-13*H*EL**2)**2<C*EL**2 and
         any(z==1 and role==(31,) and l<=L<=U<=u and L%step==U%step==l%step
             for z,role,l,u,step in live),
         "pinned original singleton failed")
    need(pos["first"]<=q<=pos["last"] and q%pos["D"]==pos["r"]
         and q%289==1 and pow(root17,17,q)==3 and gcd(M,q)==1
         and M%289==222 and pow(3,2584,M)==M-1
         and all(gcd(pow(3,5168//p,M)-1,M)==1 for p in (2,17,19)),
         "owner order or high/low class input")
    witness=pow(2,M-1,M)
    need(witness!=1,"expected authentic composite stock witness")
    zeta=pow(3,304,M)
    need(pow(zeta,17,M)==1 and gcd(M,zeta-1)==1,
         "primitive seventeenth roots not certified")

    R=Algebra(M,engine["polymul"])
    tails=previous["projected_cofactor"]["tails"]
    forced["certify_prime"](q,tails)
    forced["certify_prime"](RAW_LOW,(17,19,29))
    need(pow(3,2584,RAW_LOW)==RAW_LOW-1 and
         all(pow(3,5168//p,RAW_LOW)!=1 for p in (2,17,19))
         and RAW_LOW%289!=1 and gcd(M,RAW_LOW)==1,
         "raw low-class control did not authenticate")
    beta_exp=(q-1)//2
    need(beta_exp==2**3*17**2*19*11*prod(tails) and
         all(p%17!=1 for p in (2,17,19,11,*tails)),
         "norm-one exponent has forbidden support")
    unit=R.add(R.power(R.beta(1,zeta),beta_exp),R.scale(R.one,-1))
    genuine=support(R,unit)
    full_genuine=support(R,R.add(R.power(R.beta(1,zeta),2*beta_exp),R.scale(R.one,-1)))
    need(genuine["norm_gcd"]==full_genuine["norm_gcd"]==1,
         "actual high split found, isolate the divisor")

    # These probes use M itself as exponent and no smooth-tail threshold.
    x_to_M=R.power(R.x,M)
    defects=[]
    for b in (1,2,3,5,11,17):
        f=R.add(R.power([-b%M,1]+[0]*15,M),R.scale(x_to_M,-1))
        f=R.add(f,R.scale(R.one,pow(b,M,M)))
        hit=support(R,f)
        need(hit["norm_gcd"]==1,"actual defect factor, check its support")
        defects.append(dict(b=b,**hit))

    primitive=determinant(SHORT)
    pshort=RAW_LOW**2
    scaled=determinant([pshort*c for c in SHORT])
    need(primitive==97*q and eval_poly(SHORT,root17,q)==0 and
         gcd(M,primitive)==1 and R.norm([c%M for c in SHORT])==primitive%M and
         scaled==pshort**17*primitive and gcd(primitive,RAW_LOW)==1 and
         gcd(M*RAW_LOW**2*q,scaled)==RAW_LOW**2*q and
         gcd(M*RAW_LOW**2*q,scaled//pshort**17)==q,
         "short annihilator or content valuation control")
    z=next(power for b in range(2,80) if (power:=pow(b,(q-1)//17,q))!=1)
    controls=positive_controls(R,beta_exp,M,q,root17,z)
    native_control=forced["validate_native_projection"](native,E,lane,M,gates)
    need(native_control["exact_squares"] is None and native_control["N_mod_e"]>0,
         "projected singleton cannot supply a literal integer quotient")

    Uq=pos["last"]
    box=0
    while (box+1)**17<=Uq:
        box+=1
    need(box==16 and all(abs(c)<=9 for c in SHORT),"short box bound")
    return dict(receiver=tags[0],anchors=tags,j=1,state=1,key=KEY,signed_keys_open=44,
                stock_sha256=hnum(M),literal_height=[EL,EU],native_lane=lane,
                forced_cofactor_lane=pos,predecessor_sha256=PINS[FORCED+"receipt.json"],
                actual_stock=dict(bits=M.bit_length(),mod289=M%289,
                    composite_witness_sha256=hnum(witness),base2_fermat_gcd=gcd(witness-1,M),
                    a_low_prime_exists=True,norm_one_half=genuine,norm_one_full=full_genuine,frobenius_defects=defects,
                    extracted_factor=None),
                augmentation=controls,short_control=dict(coefficients=SHORT,
                    integer_norm=primitive,inert_scaled_valuation=34,
                    low_prime=RAW_LOW,high_projected_prime=q,stock_gcd=1),
                box=dict(height=box,dimension=17,sign_normalized_candidates=((2*box+1)**17-1)//2),
                native_projection=native_control,
                original_singleton_open=True)


if __name__=="__main__":
    need(len(sys.argv)==2,"usage: replay.py PINNED_DEPENDENCY_DIRECTORY")
    print(dumps(run(Path(sys.argv[1]).resolve()),sort_keys=True,separators=(",",":")))
