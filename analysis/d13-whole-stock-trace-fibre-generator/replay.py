#!/usr/bin/env python3
"""Generate exact D13 reciprocal mates in an authenticated trace fibre."""
from ast import literal_eval
from fractions import Fraction
from functools import cache
from hashlib import sha1, sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from sys import argv

M = 22610
B, g = 3**92378, 3**M
A, S = (B-g)//2,(B+g)//2
C = 13*A
EXP = (20748,45220,13260,184756,15708,20020,12540)
MARKS = (73,1181,29,5501,53,956353,5301533)
INERT = (7,11,19,23,31,101399)

def require(test, reason):
    if not test:
        raise ValueError(reason)

def read(path, sha, blob):
    raw = Path(path).read_bytes()
    require(sha256(raw).hexdigest() == sha and sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == blob,
            "immutable source")
    return raw

def exact(x, y):
    q,r = divmod(x,y)
    require(not r, "literal quotient")
    return q

def ceildiv(x,y):
    return -((-x)//y)

def square(x):
    return x >= 0 and isqrt(x)**2 == x

@cache
def cyclo(n):
    ds = {d for j in range(1,isqrt(n)+1) if n%j == 0 for d in (j,n//j)}
    return exact(3**n-1,prod(cyclo(d) for d in ds if d<n))

def ordinary_norms(a,b,d,t):
    L,T = b-13*a,t-13*d
    require(a*b == A and d*t == S and min(a,b,d,t)>0 and L<0 and T!=0, "directed literal axes")
    require((b+13*a)**2-L*L == 52*A and (t+13*d)**2-T*T == 52*S, "original square differences")
    x,y = exact(3*L+2*T,26),exact(3*T-2*L,26)
    w = (x,y)
    wa,wd,wad = (x+3*a,y-2*a),(x+2*d,y+3*d),(x+3*a+2*d,y-2*a+3*d)
    def signed(v,z):
        return 2*(v[0]*z[0]-v[1]*z[1]),2*(v[0]*z[1]+v[1]*z[0])
    p,q = signed(w,wad),signed(wa,wd)
    U = exact(169*(a*a+d*d)+b*b+t*t,26)
    require(B<U and U*U<=2*B*B+25 and (U%64,U%3)==(27,2) and L*L+T*T==26*(U-B),
            "ordinary height and both heads")
    require(tuple(y-x for x,y in zip(p,q)) == (24*a*d,10*a*d)
            and (sum(x*x for x in p),sum(x*x for x in q)) == (U*U-B*B,U*U-g*g),
            "original 3-2i and both signed Gaussian norms")
    require(all((pow(U,2,p)-pow(3,E,p))%p for p in INERT for E in EXP), "all 42 inert")
    return U

def rounded_root(n, up):
    r = isqrt(n)
    return r+int(up and r*r != n)

def direct_box(product, low, high):
    a = ceildiv(low+rounded_root(low*low+52*product,True),2)
    b = (high+rounded_root(high*high+52*product,False))//2
    def f(v,z):
        return v*v-13*product-z*v
    require(f(a-1,low)<0<=f(a,low) and f(b,high)<=0<f(b+1,high),"direct endpoints and seams")
    return a,b

def clipped(U,a,b,d,t,sign):
    W = isqrt(26*(U-B)-1)
    require(-W <= b-13*a <= -1, "fixed original minus cut")
    lo,hi = (1,W) if sign>0 else (-W,-1)
    b0,b1 = direct_box(A,-W,-1)
    t0,t1 = direct_box(S,lo,hi)
    d0 = ceildiv(rounded_root(hi*hi+52*S,True)-hi,26)
    d1 = (isqrt(lo*lo+52*S)-lo)//26
    def f(v,z):
        return S-13*v*v-z*v
    require(f(d0-1,hi)>0>=f(d0,hi) and f(d1,lo)>=0>f(d1+1,lo),
            "both inverse endpoint seams")
    require(b0<=b<=b1 and t0<=t<=t1 and d0<=d<=d1 and lo<=t-13*d<=hi and d1<2*d0,
            "both fixed directed endpoint cuts")
    require(4*W*W<9*13*S and 7*U<10*B,"signed width estimate")
    return W

def content(U,d,t):
    require(d*t==S and gcd(t,C//g)==1,"literal product and exact t unit")
    W=26*U-169*d*d-t*t
    return W,gcd(W,C),W*W-4*C*C

def hexhash(n):
    return sha256(format(n,"x").encode()).hexdigest()

def balance(q,D):
    cap=1<<((D.bit_length()+1)//2)
    a,x,b,y=D,q%D,0,1
    count=0
    while x>cap:
        j,r=divmod(a,x)
        a,x,b,y=x,r,y,b-j*y
        count+=1
    require(x and y and abs(y)<=cap and (x-q*y)%D==0,"verified short modular ratio")
    return x,y,count

def rectangle(e,k,phase):
    R0=3**phase*k
    S0=3**(M-phase)*e
    return min(R0,52*S0),min(S0,4*R0//13)

def roots_from_polynomial(c):
    a,b,d=c
    disc=b*b-4*a*d
    if not square(disc):
        return []
    q=isqrt(disc)
    roots=[]
    for z in sorted({Fraction(-b+q,2*a),Fraction(-b-q,2*a)}):
        if z>0 and square(z.numerator) and square(z.denominator):
            roots.append((isqrt(z.numerator),isqrt(z.denominator)))
    return roots

def split_polynomial(D,d0,t0,ds,ts,R,S0):
    require(ds*ts==d0*t0==S and gcd(D,d0*t0)==1,"authenticated split trace and units")
    inv=pow(d0*d0,-1,D)
    h=169*ds*ds+ts*ts
    z1=ts*ts*inv%D
    z2=169*ds*ds*inv%D
    a,b,n1=balance(z1,D)
    c,d,n2=balance(z2,D)
    coeff=b*d,-(a*d+b*c),a*c
    require(coeff[0]!=0 and (coeff[1]+coeff[0]*h*inv)%D==0
            and (coeff[2]-coeff[0]*169*t0*t0*inv)%D==0,
            "exact wide product congruence certificate")
    magnitude=(abs(b)*R*R+abs(a)*S0*S0)*(abs(d)*R*R+abs(c)*S0*S0)
    require(magnitude<D,"modular product vanishes as a strict integer identity")
    roots=roots_from_polynomial(coeff)
    factor_roots=set()
    for numerator,denominator in ((a,b),(c,d)):
        x=Fraction(numerator,denominator)
        if x>0 and square(x.numerator) and square(x.denominator):
            factor_roots.add((isqrt(x.numerator),isqrt(x.denominator)))
    require(set(roots)==factor_roots,"independent root extraction by product and discriminant")
    return roots, [n1,n2], magnitude.bit_length(), coeff

def vp3(n):
    e=0
    while n%3==0:
        e+=1
        n//=3
    return n,e

def reconstruct(U,D,Q,trace,d0,t0,e,k,phase,F0,G0,N,R,S0,roots):
    result=[]
    for r,s in roots:
        report={"ratio":[r,s]}
        result.append(report)
        if r>R or s>S0 or 4*r<=13*s or r>=52*s:
            report["verdict"]="outside_original_ratio_box"
            continue
        u,i=vp3(r)
        v,j=vp3(s)
        tau=M-phase+i-j
        if not 0<=tau<=M or k%u or e%v:
            report["verdict"]="literal_owner_or_phase_veto"
            continue
        ee,kk=exact(k,u)*v,exact(e,v)*u
        d,t=3**(M-tau)*G0*ee,3**tau*F0*kk
        require(ee*kk==N and d*t==S and r*d==s*t0 and s*t==r*d0,
                "exact literal phase and both axis products")
        W,cont,disc=content(U,d,t)
        require((W-trace)%D==0,"actual mate pays original wide congruence")
        report.update({"phase":tau,"W_minus_trace_zero":W==trace,"plus_d_sha256":hexhash(d),"linear_wide_address_sha256":hexhash(r*pow(s,-1,Q)%Q),"content_square":square(cont)})
        B0=26*(U-B)
        T=t-13*d
        if T==0 or T*T>=B0:
            report["verdict"]="directed_plus_cut"
            continue
        if not square(W-2*C) or not square(W+2*C):
            require(not square(disc) or not square(cont),"integer signed square veto")
            report["verdict"]="integer_signed_square_veto"
            continue
        L,M0=-isqrt(W-2*C),isqrt(W+2*C)
        a,ar=divmod(M0-L,26)
        b,br=divmod(M0+L,2)
        if L==0 or ar or br or min(a,b)<=0 or a*b!=A or (3*L+2*T)%26 or (3*T-2*L)%26:
            report["verdict"]="literal_minus_or_direction_veto"
            continue
        clipped(U,a,b,d,t,1 if T>0 else -1)
        require(ordinary_norms(a,b,d,t)==U,"exact original opposite-label fixed energy")
        report["verdict"]="original_fixed_U_positive"
    return result

def main(ax):
    row=loads(read(ax,"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
                    "08803af8305d7f7917a19729838fd394c43eda70"))[1]
    F,G=cyclo(15504),exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    D=exact(C,g)
    Q=cyclo(69768)*cyclo(11628)
    require(D%Q==0 and gcd(Q,D//Q)==1 and gcd(D,3*S)==1 and gcd(F,G)==gcd(N,F*G)==gcd(F*G*N,39)==1,
            "literal authenticated stock modulus")
    a=int(row["a_hex"],16)
    b=exact(A,a)
    d=row["q"]*3**row["ell"]*prod(cyclo(i) for i in row["J"])
    t=exact(S,d)
    U=ordinary_norms(a,b,d,t)
    require(U%2**32==337744603 and hexhash(U)==row["expected_U_hex_sha256"]
            and all((v%p==0)==bool((i&j).bit_count()%2) and v!=0 for i,E in enumerate(EXP,1)
                    for j,p in enumerate(MARKS,1) for v in ((pow(U,2,p*p)-pow(3,E,p*p))%(p*p),)),
            "pinned true receiver, 49 exact cells and original gates")
    clipped(U,a,b,d,t,1)
    e,k=exact(d,3**21179*F),exact(t,3**1431*G)
    eg,kg=exact(k,97)*6529,exact(e,6529)*97
    dg,tg=3**1424*G*eg,3**21186*F*kg
    aG,bG=exact(a,53923)*68477,exact(b,68477)*53923
    UG=ordinary_norms(aG,bG,dg,tg)
    require(e*k==eg*kg==N and UG%2**32==555970075 and UG!=U,"authentic G own receiver")
    clipped(U,aG,bG,dg,tg,1)
    WF,CF,_=content(U,d,t)
    WG,CG,delta=content(U,dg,tg)
    require(CF==CG==4 and not square(delta)
            and all(pow((WG+sg*2*C)%p,(p-1)//2,p)==1 for p in (37,109) for sg in (-1,1)),
            "native local-pass, full integer failure")
    cases=(
        ("F_donor_equal_original_trace",F,G,e,k,1431,d,t,d,t,WF,["literal_owner_or_phase_veto"]),
        ("F_donor_adverse_trace",F,G,e,k,1431,d,t,dg,tg,WG,["integer_signed_square_veto"]),
        ("G_donor_original_trace",G,F,eg,kg,21186,dg,tg,d,t,WF,["original_fixed_U_positive"]),
    )
    rows={}
    for label,F0,G0,ee,kk,phase,d0,t0,ds,ts,trace,expected in cases:
        R,S0=rectangle(ee,kk,phase)
        require(7*U<10*B and 7*UG<10*B,"original height constants")
        bound=R**4+R*R*S0*S0+S0**4
        generic_cap=1<<(2*((D.bit_length()+2)//3))
        require(generic_cap*bound<D and 3*bound**3<D,"uniform ternary coefficient-box height")
        roots,steps,bits,coeff=split_polynomial(D,d0,t0,ds,ts,R,S0)
        addresses=reconstruct(U,D,Q,trace,d0,t0,ee,kk,phase,F0,G0,N,R,S0,roots)
        require([x["verdict"] for x in addresses]==expected,"entire specified trace fibre")
        rows[label]={"traces_residue_sha256":hexhash(trace%D),"rectangle_bits":[R.bit_length(),S0.bit_length()],
                     "integer_product_bound_bits":bits,"generic_bound_bits":(generic_cap*bound).bit_length(),
                     "euclid_steps":steps,"polynomial_sha256":list(map(hexhash,coeff)),"candidates":addresses}
    print(dumps({"fixed_U_tag":U%2**32,"G_own_tag":UG%2**32,"modulus_bits":D.bit_length(),
                 "modulus_sha256":hexhash(D),"linear_address_modulus_bits":Q.bit_length(),"fibres":rows},sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    main(*argv[1:])
