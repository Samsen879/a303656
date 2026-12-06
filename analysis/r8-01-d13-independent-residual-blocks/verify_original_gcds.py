#!/usr/bin/env python3
"""Independent R8 source audit of R7's two ordinary integer gcds.

Only Python standard library; no producer implementation imports; no trial
division of C or R. Small cyclotomic INDEX factorization is not R factoring.
Reads the exact supplied original input bytes. Writes only --output.
"""
import argparse
import ast
import hashlib
import json
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter, process_time

PINS = {
    'axes.json': '9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88',
    'bridge_case.json': 'a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6',
    'compact_stock.txt': '5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6',
}
SMALL = ((5,(1,2)), (53,(2,7)), (1697,(4,-41)), (4289,(8,65)),
         (5501,(5,74)), (87613,(42,-293)), (5301533,(1237,1942)))

def hx(n):
    return hashlib.sha256(format(n,'x').encode()).hexdigest()

def mul(x,y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])

def bar(x): return (x[0],-x[1])
def norm(x): return x[0]*x[0]+x[1]*x[1]

def divide(x,y):
    n=norm(y); z=mul(x,bar(y))
    a,ra=divmod(z[0],n); b,rb=divmod(z[1],n)
    assert ra==rb==0
    return (a,b)

def mobius(n):
    sign=1; p=2
    while p*p<=n:
        if n%p==0:
            n//=p;sign=-sign
            if n%p==0:return 0
            while n%p==0:n//=p
        p+=1
    return -sign if n>1 else sign

@cache
def phi3(n):
    numer=denom=1
    for k in range(1,isqrt(n)+1):
        if n%k:continue
        for d in ((k,) if k*k==n else (k,n//k)):
            m=mobius(n//d)
            if m==1:numer*=3**d-1
            elif m==-1:denom*=3**d-1
    z,r=divmod(numer,denom);assert r==0
    return z

def valuation(x,p):
    assert x!=0
    e=0
    while x%p==0:x//=p;e+=1
    return e

def ggcd(x,y):
    # Exact nearest Gaussian quotient; used only on the toy input below.
    while y!=(0,0):
        n=norm(y); z=mul(x,bar(y))
        q=((2*z[0]+n)//(2*n),(2*z[1]+n)//(2*n))
        p=mul(q,y);x,y=y,(x[0]-p[0],x[1]-p[1])
    return x

def audit(folder):
    raw={n:(folder/n).read_bytes() for n in PINS}
    assert {n:hashlib.sha256(x).hexdigest() for n,x in raw.items()}==PINS
    seed=json.loads(raw['axes.json'])[0]
    bridge=json.loads(raw['bridge_case.json'])
    f=[int(s,16)**e for s,e in ast.literal_eval(raw['compact_stock.txt'].decode())]
    m=22610; B=3**92378; g=3**m; A=(B-g)//2;S=(B+g)//2
    a=int(seed['a_hex'],16)
    d=seed['q']*3**seed['ell']*prod(phi3(n) for n in seed['J'])
    assert A%a==S%d==0
    b,t=A//a,S//d
    L,T=b-13*a,t-13*d
    sigma=L*L+T*T
    assert sigma%676==0
    C=sigma//676
    assert (5*L+12*T)%338==(5*T-12*L)%338==0
    beta=((5*L+12*T)//338,(5*T-12*L)//338)
    assert norm(beta)==C and gcd(*beta)==1
    assert (169*a*a+b*b+169*d*d+t*t)%26==0
    U=(169*a*a+b*b+169*d*d+t*t)//26
    assert sigma==26*(U-B)
    assert hx(U)==seed['expected_U_hex_sha256']
    assert U%2**32==1694572635
    assert (U%64,U%3)==(27,2) and B<U<=isqrt(2*B*B+25)
    markers=(73,1181,29,5501,53,956353,5301533)
    exponents=(20748,45220,13260,184756,15708,20020,12540)
    inerts=(7,11,19,23,31,101399)
    for i,e in enumerate(exponents,1):
        for j,p in enumerate(markers,1):
            v=(pow(U,2,p*p)-pow(3,e,p*p))%(p*p)
            assert ((v%p==0) and v!=0) if (i&j).bit_count()%2 else v%p!=0
        assert all(pow(U,2,p)!=pow(3,e,p) for p in inerts)
    F,G=f[34],f[36];H=F*G;N=S//(g*H)
    assert prod(f)*g==S and F==phi3(15504) and 5302369*G==phi3(139536)
    assert gcd(F,G)==gcd(H,N)==gcd(H,78)==1
    assert gcd(d,H)==F and valuation(t,3)==3124
    delta=(1,0)
    for p,z in SMALL:
        assert norm(z)==p
        delta=mul(delta,z)
    D=prod(p for p,z in SMALL);R=C//D
    assert norm(delta)==D and C%D==0 and gcd(R,A*S*D)==1
    gamma=divide(beta,delta)
    assert norm(gamma)==R and gcd(*gamma)==1
    assert hx(R)=='a0f276f2c644f57abc3f4a4a918fc44c63fe7c159d55c666268e47ae9146b9e2'
    j=(-L*pow(T,-1,R))%R
    assert j==(-beta[0]*pow(beta[1],-1,R))%R
    assert j==(-gamma[0]*pow(gamma[1],-1,R))%R
    assert (j*j+1)%R==0
    assert hx(j)=='e864a069e6c8b103e586ba7c5bd5e16eb0dddb15394523fd68d0f2191fbf009d'
    ep,em=gcd(R,L+j*T),gcd(R,L-j*T)
    cp=A*d+j*S*a-13*a*d*(a+j*d)
    cm=A*d-j*S*a-13*a*d*(a-j*d)
    assert cp==a*d*(L+j*T) and cm==a*d*(L-j*T)
    assert (ep,em)==(gcd(R,cp),gcd(R,cm))==(R,1)
    L0,L1=(int(x,16) for x in bridge['bridge'])
    assert L<L0<L1<0<T
    rows=[]
    for selected,complement,label in (
        ({53,1697,5501},True,'C/494765441'),
        ({53,4289,87613},True,'C/19915924321'),
        ({5,5501,5301533},False,'145818665165'),
        ({5,4289,5501,87613,5301533},False,'54794594339912810905')):
        gamma_s=(1,0)
        for p,z in SMALL:
            if p in selected:gamma_s=mul(gamma_s,z)
        gamma_h=divide(beta,gamma_s) if complement else gamma_s
        point=mul(divide(beta,gamma_h),bar(gamma_h))
        lp,tp=10*point[0]-24*point[1],24*point[0]+10*point[1]
        if tp<0:point=(-point[0],-point[1]);lp,tp=-lp,-tp
        assert norm(point)==C and L0<=lp<=L1 and tp>0
        assert (3*lp+2*tp)%26==(3*tp-2*lp)%26==0
        assert point[0]%2==1 and point[1]%4==2
        h=norm(gamma_h)
        pg,mg=gcd(R,lp+j*tp),gcd(R,lp-j*tp)
        assert pg*mg==R and (pg,mg)==(gcd(C//h,R),gcd(h,R))
        prime=23 if label=='54794594339912810905' else 11
        ra,rs=(lp*lp+52*A)%prime,(tp*tp+52*S)%prime
        squares={v*v%prime for v in range(prime)}
        assert ra not in squares and rs not in squares
        rows.append({'h':label,'h_greater_than_complement':h>C//h,
                     'E_plus':'1' if pg==1 else 'R','E_minus':'1' if mg==1 else 'R',
                     'original_R1_modulus':prime,'original_R1_residue':ra,'aux_V2_residue':rs,
                     'in_original_L_window':True,'full_mother_target':False})
    # Keep actual A/S divisor data, but intentionally drop only the fixed
    # U circle equation by moving to another genuine S-side factor pair.
    dm=d//3;tm=3*t;lm=L;tt=tm-13*dm
    assert dm>0 and dm*tm==S and a*b==A
    assert gcd(a*dm,R)==1
    p_mut,m_mut=gcd(R,lm+j*tt),gcd(R,lm-j*tt)
    assert lm*lm+tt*tt!=sigma
    assert p_mut*m_mut!=R
    # Independent repeated-prime-power and nonprimitive toy: norm 125.
    toy_gamma=(11,2);toy_beta=(5,10);toy_R=125
    toy_j=(-11*pow(2,-1,toy_R))%toy_R
    assert norm(toy_gamma)==norm(toy_beta)==toy_R
    tp,tm=gcd(toy_R,toy_beta[0]+toy_j*toy_beta[1]),gcd(toy_R,toy_beta[0]-toy_j*toy_beta[1])
    assert (tp,tm)==(25,5) and gcd(tp,tm)==5
    assert norm(ggcd(toy_beta,toy_gamma))==tp
    assert norm(ggcd(toy_beta,bar(toy_gamma)))==tm
    toy_count=0
    for x in range(-12,13):
        for y in range(-12,13):
            assert norm(ggcd((x,y),toy_gamma))==gcd(toy_R,x+toy_j*y)
            assert norm(ggcd((x,y),bar(toy_gamma)))==gcd(toy_R,x-toy_j*y)
            toy_count+=1
    return {'status':'PASS','raw_input_pins':PINS,'U_hex_sha256':hx(U),'U_tag':U%2**32,
            'R_bits':R.bit_length(),'R_hex_sha256':hx(R),'iota_hex_sha256':hx(j),
            'anchor':{'E_plus':'R','E_minus':1,'gcd_and_cubic_equal':True,
                      'actual_J':'f34','tau':3124,'original_geometry_and_four_roots':True,
                      'below_original_bridge':True},
            'four_actual_circle_controls':rows,
            'actual_divisor_pair_missing_circle_control':{'circle_equation':False,
                 'E_plus_bits':p_mut.bit_length(),'E_minus_bits':m_mut.bit_length(),
                 'product_equals_R':False},
            'nonprimitive_repeated_power_toy':{'R':125,'target_content':5,'E_plus':tp,
                   'E_minus':tm,'gcd_of_Es':gcd(tp,tm),'625_signed_points_checked':toy_count},
            'claims_not_made':['R squarefree','actual proper factor of R','new original bridge axis',
                               'complete external source exclusion']}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    wall=perf_counter();cpu=process_time()
    out=audit(args.inputs)
    out['wall_seconds']=perf_counter()-wall;out['cpu_seconds']=process_time()-cpu
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
