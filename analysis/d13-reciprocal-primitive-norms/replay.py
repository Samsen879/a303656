#!/usr/bin/env python3
"""Reciprocal primitive-norm screens at the literal #2217 G receiver."""
from contextlib import redirect_stdout
from functools import cache
from hashlib import sha1,sha256
from io import StringIO
from json import dumps
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from sys import argv

SHA="9ca6882ef2f0a26968cdafa3f2e82ce6c9ab8adb34bdb776f650663aaefd1fec"
BLOB="552f1acd7ded16f4ea4428984f46504a4116f424"
M=22610
B,g=3**92378,3**M
A,S=(B-g)//2,(B+g)//2
VMAX=isqrt(2*B*B+25)
ROWS=(73,1181,29,5501,53,956353,5301533)
EXP=(20748,45220,13260,184756,15708,20020,12540)
INERT=(7,11,19,23,31,101399)


def need(ok,label):
    if not ok:
        raise ValueError(label)


def exact(x,d):
    y,r=divmod(x,d)
    need(r==0,"literal division")
    return y


def hexhash(x):
    return sha256(format(x,"x").encode()).hexdigest()


@cache
def cyclo(n):
    divisors={d for j in range(1,isqrt(n)+1) if n%j==0 for d in (j,n//j)}
    return exact(3**n-1,prod(cyclo(d) for d in divisors if d<n))


def val(n,p):
    need(n>0,"positive valuation input")
    lo,hi=0,1
    while n%p**hi==0:
        lo,hi=hi,2*hi
    while hi-lo>1:
        k=(hi+lo)//2
        if n%p**k==0:
            lo=k
        else:
            hi=k
    return lo


def jacobi(a,n):
    need(n>0 and n%2==1,"odd positive Jacobi modulus")
    a%=n
    sign=1
    while a:
        low=(a&-a).bit_length()-1
        if low%2 and n%8 in (3,5):
            sign=-sign
        a>>=low
        if a%4==n%4==3:
            sign=-sign
        a,n=n%a,a
    return sign if n==1 else 0


def windows(U):
    W=isqrt(26*(U-B)-1)

    def exact_window(product,lo,hi):
        def at(s,up):
            q=s*s+52*product
            x=isqrt(q)
            return (s+x+int(x*x!=q)+1)//2 if up else (s+x)//2
        a,b=at(lo,True),at(hi,False)

        def read(x,T):
            return x*x-13*product-T*x

        need(read(a-1,lo)<0<=read(a,lo) and read(b,hi)<=0<read(b+1,hi),
             "four original signed endpoint seams")
        return a,b

    return W,exact_window(A,1,W),exact_window(S,-W,-1)


def native(a,b,d,t,W,bbox,tbox):
    need(a*b==A and d*t==S and bbox[0]<=b<=bbox[1] and tbox[0]<=t<=tbox[1],
         "literal original global products and both endpoint windows")
    L,M0,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    need(1<=L<=W and -W<=T<=-1 and M0*M0-L*L==52*A and V*V-T*T==52*S,
         "original two signed square differences")
    x,y=exact(3*L+2*T,26),exact(3*T-2*L,26)
    p=(x,y)
    q=(x+3*a,y-2*a)
    r=(x+2*d,y+3*d)
    s=(q[0]+2*d,q[1]+3*d)

    def gaussian(u,v):
        return 2*(u[0]*v[0]-u[1]*v[1]),2*(u[0]*v[1]+u[1]*v[0])

    E=169*(a*a+d*d)+b*b+t*t
    U=exact(E,26)
    P,Q=gaussian(p,s),gaussian(q,r)
    need(B<U<=VMAX and (U%64,U%3)==(27,2)
         and sum(x*x for x in P)==U*U-B*B and sum(x*x for x in Q)==U*U-g*g
         and tuple(y-x for x,y in zip(P,Q))==(24*a*d,10*a*d),
         "own ordinary height, two heads and signed Gaussian norms")
    marks=[]
    for j,p in enumerate(ROWS,1):
        v=[(pow(U,2,p*p)-pow(3,i,p*p))%(p*p) for i in EXP]
        if all((x%p==0)==bool((i&j).bit_count()%2) and x!=0 for i,x in enumerate(v,1)):
            marks.append(p)
    inert=all((pow(U,2,p)-pow(3,i,p))%p for p in INERT for i in EXP)
    return U,marks,inert


def reciprocal_certificate(a,b,d,t,U,Uown):
    h,j=gcd(b,t),gcd(a,d)
    u,v=exact(t,h),exact(b,h)
    c,w=exact(d,j),exact(a,j)
    plus,minus=u*u+v*v,c*c+w*w
    need(g%(h*j)==0 and plus%3!=0 and minus%3!=0
         and gcd(plus,a*a+d*d)==1 and gcd(minus,b*b+t*t)==1
         and gcd(plus,minus)==gcd(b,plus)==gcd(a,minus)==1
         and plus*minus*h*h*j*j>=B*B and plus*minus>26*(VMAX-B),
         "exact coprime norm moduli exceed the signed energy corridor")
    need(plus%169!=0 and plus%13==0 and minus%13!=0 and (plus*minus)%2==1,
         "native primitive 13 and parity")
    p=(26*U*b*b+169*B*g)%plus
    m=(26*U*a*a+B*g)%minus
    delta=26*(U-Uown)
    need(p==delta*b*b%plus and m==delta*a*a%minus
         and abs(delta)<=26*(U-B) and (p==m==0)==(U==Uown),
         "congruences are jointly equivalent to fixed energy")
    J1,J2=jacobi(26*U,exact(plus,13)),jacobi(26*U,minus)
    return {"primitive_norm_moduli_sha256":[hexhash(plus),hexhash(minus)],
            "primitive_norm_moduli_bits":[plus.bit_length(),minus.bit_length()],
            "reciprocal_residue_sha256":[hexhash(p),hexhash(m)],
            "both_exact_congruences":p==m==0,"aggregate_jacobi":[J1,J2],
            "scaling_exponents":[val(h,3),val(j,3)]},u,v


def changed(a,b,remove,add):
    den,num=prod(remove),prod(add)
    need(gcd(den,num)==1 and num%2704==den%2704,"same mod169 and dyadic owner addresses")
    return exact(a,den)*num,exact(b,num)*den


def main(path):
    raw=Path(path).read_bytes()
    need(sha256(raw).hexdigest()==SHA and sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==BLOB,
         "immutable literal #2217 source")
    with redirect_stdout(StringIO()):
        S0=run_path(path)
    a,b,d,t,U=map(S0.__getitem__,("a","b","d","e","U"))
    need(U%2**32==3605247835 and hexhash(U)=="5af84ac3bdfdb7b95df77b4a127009fb74728b4fb8e32160a06d2368bb60587c"
         and U%13==3 and val(a,3)==M and val(d,3)==13 and gcd(A,S)==g
         and A*A-S*S==-B*g and (B//g)**2>26*(VMAX-B),"native receiver and global gap")
    F=cyclo(15504)
    G=exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    tau=M-13
    e,k=exact(d,G*3**13),exact(t,F*3**tau)
    need(e*k==N and gcd(N,3)==1,"literal original G phase")
    W,bbox,tbox=windows(U)
    measured,marked,target_inert=native(a,b,d,t,W,bbox,tbox)
    need(measured==U and marked==[73,29,5501,53,956353] and target_inert,"all actual source gate outcomes")
    cert,_,_=reciprocal_certificate(a,b,d,t,U,measured)
    need(cert["both_exact_congruences"] and cert["aggregate_jacobi"]==[1,1],"positive reciprocal certificate")
    results=[]
    for remove,add,p,expected_tag,expected_jacobi in (
        ((19,103,3079),(647,12853),29,2459397019,[1,1]),
        ((5,41,738721),(6481,25309),197,2262672219,[-1,-1]),
    ):
        need(all(p%k for k in range(2,isqrt(p)+1)),"literal prime obstruction")
        aa,bb=changed(a,b,remove,add)
        own,rows,inert=native(aa,bb,d,t,W,bbox,tbox)
        need(own%2**32==expected_tag and own!=U and inert and val(aa,3)==M and
             bb%169==b%169 and d==G*3**13*e and t==F*3**tau*k and e*k==N,
             "actual distinct fixed-phase stock control with original directed cuts")
        check,u,v=reciprocal_certificate(aa,bb,d,t,U,own)
        want=t*pow(b,-1,169)%169
        rho=u*pow(v,-1,p)%p
        need(u*pow(v,-1,169)%169==want and gcd(bb,t)==gcd(b,t)==1
             and pow(26*U,(p-1)//2,p)==p-1 and (rho*rho+1)%p==0
             and not check["both_exact_congruences"] and check["aggregate_jacobi"]==expected_jacobi,
             "new cross-family quadratic obstruction despite original slope address")
        if p==29:
            plus=u*u+v*v
            need(val(plus,p)==1 and jacobi(26*U,exact(plus,13*p))==-1,
                 "actual Jacobi cancellation, not merely an even exponent")
            check["jacobi_after_removing_29"]=-1
        check.update({"tag":expected_tag,"prime":p,"rho_mod_prime":rho,
                      "target_26U_mod_prime":26*U%p,"prime_multiplicity_in_norm":val(u*u+v*v,p),
                      "removed":remove,"added":add,"own_rows":rows,"own_all_42_inert":inert,
                      "retains_original_rho_mod169":want,"original_phase":tau,"literal_ek_N":True})
        results.append(check)
    print(dumps({"target":{"tag":3605247835,"label":"G","tau":tau,
                           "owns_exact_rows":marked,"all_42_inert":target_inert,"certificate":cert},
                 "signed_sheet":"L>0>T","actual_endpoint_hashes":[list(map(hexhash,bbox)),list(map(hexhash,tbox))],
                 "N_sha256":hexhash(N),"new_controls":results},separators=(",",":"),sort_keys=True))


if __name__=="__main__":
    if len(argv)!=2:
        raise SystemExit("usage: replay.py LITERAL_2217.py")
    main(argv[1])
