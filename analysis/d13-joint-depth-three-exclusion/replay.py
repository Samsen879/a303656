#!/usr/bin/env python3
"""Native D13 common-point obstruction at 17 and signed 17/19 gate."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import comb, isqrt
from pathlib import Path
from runpy import run_path

PHASE_SHA = "302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
RECT_SHA = "4dd990e6080b5956c81cb20e32674cbcef5341ca29629ad862d578aa1c539488"
OUTSIDE_SHA = "fd5a1fe0e7226552f2fb65221b0a61207de56835a2b8338ad6435ebe5a8f68ee"
BOUND_SHA = "7963c8beef278fb1f040aee28b3533063de1554bd54fbcbf92dcf2c2b7e1a220"

def need(ok, why):
    if not ok:
        raise ValueError(why)

def pin(path, digest):
    data = path.read_bytes()
    need(sha256(data).hexdigest()==digest, "wrong SHA: "+path.name)
    return data

def module(path,digest):
    pin(path,digest)
    return run_path(str(path))

def vp(n,p):
    need(n != 0, "valuation of zero")
    e = 0
    while n%p==0:
        e += 1
        n //= p
    return e

def divide(n,d):
    q,r = divmod(n,d)
    need(r==0, "nonintegral quotient")
    return q

def crt(r,m,s,n):
    return r + m*((s-r)*pow(m,-1,n)%n)

def near_root(n,r,p,prec):
    x,q = r%p,p
    for _ in range(1,prec):
        x += q*(divide(n-x*x,q)*pow(2*x,-1,p)%p)
        q *= p
    need((x*x-n)%q==0, "wrong local root")
    return x

MOD17 = 17**6
def double(P,a,b,at_infinity=False):
    x,y = P
    n,d = 3*x*x+2*(b-a)*x-a*b,2*y
    if at_infinity:
        need(n%17 and d%17==0, "wrong final doubling")
        A = n*n-(b-a+2*x)*d*d
        B = n*(x*d*d-A)-y*d**3
        return -A*d*pow(B,-1,MOD17)%MOD17
    g = 17**vp(d,17)
    s = divide(n,g)*pow(divide(d,g),-1,MOD17)%MOD17
    u = (s*s-(b-a)-2*x)%MOD17
    return u,(s*(x-u)-y)%MOD17

def local17(T,V,L,M,a,b2,b4,delta):
    z = divide(delta,17**2)
    t0,v0,m0 = (divide(q,17) for q in (T,V,M))
    t = near_root(t0*t0+z,t0,17,9)
    v = near_root(v0*v0+z,v0,17,9)
    l = near_root(L*L-delta,L,17,9)
    m = near_root(m0*m0-z,m0,17,9)
    p2 = (-17**2*t*t,17**2*t*v*l)
    near2 = double(p2,a,b2)
    near4 = double(near2,a,b2)
    z2 = double(near4,a,b2,True)
    a4,b04 = divide(a,17**2),divide(b4,17**2)
    x4,y4 = -t*t,t*v*m
    u,v4 = double((x4,y4),a4,b04)
    s = (v4-y4)*pow(u-x4,-1,MOD17)%MOD17
    u3 = (s*s-(b04-a4)-u-x4)%MOD17
    v3 = (s*(x4-u3)-y4)%MOD17
    z4 = double((u3,v3),a4,b04,True)
    data = [[q%289 for q in P] for P in (near2,near4,(u3,v3))]
    return (z2,z4),data

def binomial_log(w,a,c,p,prec):
    mod = p**prec
    weights = [comb(2*j,j)*pow(4,-j,mod)%mod for j in range(prec)]
    left = [val*pow(a,-j,mod)%mod for j,val in enumerate(weights)]
    right = [val*pow(c,-j,mod)%mod for j,val in enumerate(weights)]
    u = divide(w,p*p)%mod
    s = 0
    for i in range(prec):
        n = 2*i+1
        h = vp(n,p)
        coeff = sum(left[j]*right[i-j] for j in range(i+1))
        s += coeff*p**(2*i-h)*pow(u,i,mod)*pow(n//p**h,-1,mod)
    return s%mod

def prime_trial(n):
    return n>2 and n%2==1 and all(n%k for k in range(3,isqrt(n)+1,2))

def main(raw,phase,rect,outside,index):
    older = outside["main"](raw,phase,rect)
    need(index["anchors"]==older["anchors"]==[1694572635,337744603]
         and index["original_cuts"]==older["original_cuts"]
         and all(row["index_upper_bits"]==73218 for row in index["bounds"]
                 if row["i"] in (2,4)), "wrong exact bound or receiver")
    axes = loads(raw["axes.json"])
    B,g = 3**92378,3**22610
    A,S = (B-g)//2,(B+g)//2
    U,L,M,T,V,d,t,_,_ = phase["anchor"](axes[0],A,S,B,g)
    a,alpha,b2 = 52*S,52*A,26*(U-B)
    b4 = b2+alpha
    need((b2%17,older["scaled_E4"]["curve_mod17"])==(9,[9,1])
         and [vp(x,17) for x in (T,V,L,M,a,b4)]==[1,1,0,1,2,2],
         "wrong 17 anchor premises")
    base, points = local17(T,V,L,M,a,b2,b4,0)
    units = [divide(z,17)%17 for z in base]
    y = [divide(T*V*L,17**2)%17,divide(T*V*M,17**3)%17]
    orders = [8,6]
    c = [n*pow(2*s*z,-1,17)%17 for n,s,z in zip(orders,y,units,strict=True)]
    need(points==[[237,233],[229,170],[0,272]] and units==[12,4]
         and y==[8,16] and c==[5,12], "wrong signed formal datum")
    need(vp(alpha,19)==2 and vp(V,19)==1 and
         (-6*(a+b2)*(a+b4)*212)%361==1, "wrong 19 coefficient")
    unit_rows = []
    for unit,expected in ((14,[16,6]),(3,[6,16]),(8,[10,5])):
        ZZ,_ = local17(T,V,L,M,a,b2,b4,17**3*unit)
        reads = [divide(x,17)*pow(divide(z,17),-1,17)%17
                 for x,z in zip(base,ZZ,strict=True)]
        need(reads==expected and reads==[pow(1-s*unit,-1,17) for s in c],
             "wrong depth-three side control")
        unit_rows.append([unit,*reads])

    # Retain both genuine f36 plus stock controls with literal e*k=N.
    L0,L1 = (int(v,16) for v in loads(raw["bridge_case.json"])["bridge"])
    t0 = phase["bound_t"](b2-L0*L0,S)[1]
    t1 = phase["bound_t"](b2-L1*L1,S)[0]
    F,G = phase["cyclo"](15504),divide(phase["cyclo"](139536),5302369)
    N = divide(S,g*F*G)
    low,high = 3**3124*G,3**19486*F
    ks = divide(t,low)
    actual = []
    for previous in older["plus"]:
        n,den = (int(q,16) for q in previous["ratio_parts_hex"])
        e = n*divide(ks,den)
        k = divide(N,e)
        dd,tt = low*e,high*k
        T1,V1 = tt-13*dd,tt+13*dd
        delta = T1*T1-T*T
        need(0<T1<V1 and e*k==N and dd*tt==S and
             t0<=tt<=t1 and L1*L1<=b2-T1*T1<=L0*L0 and
             V1*V1-V*V==delta and phase["hx"](delta)==previous["delta_h"] and
             vp(delta,17)==3 and divide(delta,17**3)%17==8,
             "wrong exact original stock control")
        actual.append([previous["surplus"],phase["hx"](delta),8])

    # Bounded check of local compatibility in the original real chamber.
    # This is a common real height and local fibre with no divisor claim.
    def cuts(vv):
        return (vv*vv-13*S)**2-T*T*vv*vv,vv*vv
    lo_n,lo_d=cuts(t0)
    hi_n,hi_d=cuts(t1)
    lo=max(L*L-L0*L0,-(-lo_n//lo_d))
    hi=min(L*L-L1*L1,hi_n//hi_d)
    m0,m1=17**5,19**9
    rem=crt(17**4,m0,19**3,m1)
    delta=rem+m0*m1*(-(-(lo-rem)//(m0*m1)))
    need(0<lo<=delta<=hi and (vp(delta,17),vp(delta,19))==(4,3),
         "real height residue control not in exact cut")
    ZZ,_=local17(T,V,L,M,a,b2,b4,delta)
    r17=[divide(x,17)*pow(divide(z,17),-1,289)%289
         for x,z in zip(base,ZZ,strict=True)]
    need(r17==[86,205], "wrong independent deeper 17 digits")
    mod19=19**7
    w0,w1=V*V,V*V+delta
    v0=divide(w0,19**2)
    v1=divide(w1,19**2)
    r19=[]
    for b in (b2,b4):
        u=binomial_log(w0,a,a+b,19,7)
        v=binomial_log(w1,a,a+b,19,7)
        square=v0*pow(v1,-1,mod19)*u*u*pow(v,-2,mod19)%mod19
        r19.append(near_root(square,1,19,7))
    Z=r19[0]-r19[1]
    digit19=(212*divide(alpha,19**2)*divide(delta,19**3)
             *(1-divide(delta,19**2)*pow(2*v0,-1,361)))%361
    need(divide(Z,19**5)%361==digit19 and digit19%19 and
         divide(r17[0]-r17[1],17)%17==10,"wrong joint first digits")
    # Both sigma signs = +1 in this control. 840 is enough for
    # m2=1 mod8, m4=1 mod6 and the common 5,7 phase residues.
    residues=[]
    modulus=840*289*mod19
    for u,v in zip(r17,r19,strict=True):
        residues.append(crt(crt(1,840,u,289),840*289,v,mod19))
    primes=[198473718629761,447611074580881]
    need(primes[0]!=primes[1] and all(prime_trial(p) and p<2**73218
             and p%modulus==r for p,r in zip(primes,residues,strict=True)),
         "wrong distinct prime control")
    gap=primes[0]-primes[1]
    weight=70*17*19**5
    factor=divide(gap,weight)
    need(vp(gap,17)==1 and vp(gap,19)==5 and
         divide(gap,17)%17==10 and divide(gap,19**5)%361==digit19
         and 0<abs(gap)<2**73218,"wrong signed gap control")
    return dict(anchors=older["anchors"], original_cuts=older["original_cuts"],
                group_quotient_orders=orders, y_scaled_mod17=y,
                formal_z_over_17=units, coefficient_mod17=c, doubling_points=points,
                exclusive_delta_units=[14,3], depth3_controls=unit_rows,
                f36_original_quotient_controls=actual,
                height_control=dict(delta_sha256=phase["hx"](delta),bit_lengths=[lo.bit_length(),hi.bit_length()],
                                    exact_real_cuts=True,original_divisor_claim=False,
                                    depths=[4,3],m17=r17,m19=r19,digit19_mod361=digit19,
                                    modulus=modulus,residues=residues,
                                    distinct_primes=primes,
                                    signed_gap=gap,gap_weight=weight,
                                    gap_quotient=factor))

if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    for name in ("inputs","phase","rectangle","outside17","odd_bound"):
        parser.add_argument(name,type=Path)
    args=parser.parse_args()
    phase=module(args.phase,PHASE_SHA)
    rect=module(args.rectangle,RECT_SHA)
    outside=module(args.outside17,OUTSIDE_SHA)
    data={name:pin(args.inputs/name,sha) for name,sha in phase["PINS"].items()}
    index=loads(pin(args.odd_bound,BOUND_SHA))
    print(dumps(main(data,phase,rect,outside,index),sort_keys=True,separators=(",",":")))
