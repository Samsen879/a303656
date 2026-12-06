#!/usr/bin/env python3
"""Independent, portable, standard-library-only R8 one-row replay.

Usage:
  python3 -I -B replay_one_row.py --source-dir FIXED_INPUTS CERT.json ...

Reconstructs source constants and both endpoints, proves P's polynomial
identity, checks every necessary Taylor layer of one row modulo Q^s,
checks its full signed-q/positive-w box norm, and checks the parity
contradiction using the original fact w is odd.  No generator, LLL,
multirow rank certificate, R7 group verifier, or other local module is
read or imported.  All certificate metadata claims are treated as data.
"""
import argparse
from ast import literal_eval
from functools import cache
from hashlib import sha256
from json import loads,dumps
from math import comb,gcd,isqrt,prod
from pathlib import Path
from time import perf_counter,process_time

assert __debug__, 'Run without -O.'
PINS={
 'axes.json':'9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88',
 'bridge_case.json':'a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6',
 'compact_stock.txt':'5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6'}

def exact(a,b):
    q,r=divmod(a,b);assert r==0
    return q

def ceildiv(a,b):return -(-a//b)
def hx(a):return sha256(format(a,'x').encode()).hexdigest()
def unhex(a):return int(a,16)

@cache
def phi3(n):
    divs=[d for d in range(1,isqrt(n)+1) if n%d==0]
    ds=sorted(set(divs+[n//d for d in divs]))
    return exact(3**n-1,prod(phi3(d) for d in ds if d<n))

def floorlog3(n):
    assert n>0
    lo,hi=0,n.bit_length()+1
    while lo+1<hi:
        k=(lo+hi)//2
        if 3**k<=n:lo=k
        else:hi=k
    return lo

def multiply(a,b,modulus):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]=(out[i+j]+x*y)%modulus
    return out

def reconstruct(directory):
    raw={name:(directory/name).read_bytes() for name in PINS}
    for name,digest in PINS.items():assert sha256(raw[name]).hexdigest()==digest
    rows=loads(raw['axes.json']);f=[int(h,16)**e for h,e in literal_eval(raw['compact_stock.txt'].decode())]
    m=22610;g=3**m;B=3**92378;A=(B-g)//2;S=(B+g)//2
    row=rows[0];a=int(row['a_hex'],16);b=exact(A,a)
    d=row['q']*3**row['ell']*prod(phi3(n) for n in row['J']);t=exact(S,d)
    L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    assert L<0<M and T>0 and V>0 and (T-5*L)%13==0
    U=B+exact(L*L+T*T,26)
    assert U%(2**32)==1694572635
    assert hx(U)==row['expected_U_hex_sha256']=='484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf'
    alpha,beta=52*A,26*(U-B);a0=exact(alpha,g)
    assert M*M-L*L==alpha and V*V-T*T==52*S
    assert (a0%3,beta%3,104*U%3)==(1,1,1)
    F,G=f[34],f[36];assert F==phi3(15504) and G*5302369==phi3(139536)
    assert prod(f)*g==S
    N=exact(S,g*F*G);assert N%2==1 and gcd(3,F*G*N)==1
    L0,L1=(int(z,16) for z in loads(raw['bridge_case.json'])['bridge'])
    assert L<L0<L1<0 and L0*L0<beta
    def t_cut(ell):
        rad=beta-ell*ell
        q=(isqrt(rad)+isqrt(rad+52*S))//2
        def at_or_below(z):
            w=z*z-13*S
            return w<=0 or w*w<=rad*z*z
        assert at_or_below(q) and not at_or_below(q+2)
        q+=at_or_below(q+1)
        equal=q*q>=13*S and (q*q-13*S)**2==rad*q*q
        return q,q+(not equal)
    t0=t_cut(L0)[1];t1=t_cut(L1)[0]
    assert hx(t0)=='5a21493be1eec9651aeba00aa72b5e931d6f92eb241d855eba391da88c9d2a69'
    assert hx(t1)=='182258dcf2cf08595543836c6755483a020558518c9a4b5753350d388b9b2bf9'
    fmax=floorlog3(t1//G);g_rmax=floorlog3(S//(t0*G))
    assert (fmax,g_rmax)==(4732,4729)
    true_qbound=(-L0+isqrt(L0*L0+alpha))//g
    return locals()

def check(path,s):
    data=path.read_bytes();c=loads(data)
    branch=c['branch'];rbase=c['r0'];rmax=c['rmax'];K=c['K'];power=c['power']
    assert branch in ('F','G') and isinstance(rbase,int) and rbase>0
    assert isinstance(K,int) and K>0 and isinstance(power,int) and power>=1
    assert c['m']==s['m']
    Q=3**K;big_modulus=Q**power
    assert unhex(c['mod'])==Q and unhex(c['U'])==s['U'] and unhex(c['a0'])==s['a0']
    tmin,tmax=c['tau_min'],c['tau_max']
    base=3**rbase*s['G']
    if branch=='F':
        rmin,rmax_actual=tmin,tmax
        assert rmax_actual<=s['fmax']
        lo=ceildiv(s['t0'],base);hi=s['t1']//base;axis_coefficient=base
    else:
        rmin,rmax_actual=s['m']-tmax,s['m']-tmin
        assert rmax_actual<=s['g_rmax']
        lo=ceildiv(s['S'],s['t1']*base);hi=s['S']//(s['t0']*base);axis_coefficient=13*base
    assert rbase<=rmin<=rmax_actual==rmax
    assert 0<lo<=hi and (lo,hi)==(unhex(c['lo']),unhex(c['hi']))
    assert unhex(c['c'])==axis_coefficient
    remainder=2*(s['m']-rmax)
    assert K<=min(2*s['m'],remainder) and c['remainder_valuation_min']==remainder
    qbound=unhex(c['qbound']);assert qbound>=s['true_qbound']>0
    assert unhex(c['Lbound'])>=-s['L0'] and unhex(c['Mbound'])>=isqrt(s['L0']**2+s['alpha'])
    P=list(map(unhex,c['coeffs']));assert len(P)==c['degree']+1
    assert P[0]%3==2 and all(v%3==0 for v in P[1:])
    identity=multiply(multiply(P,P,Q),[104*s['U'],-4*axis_coefficient**2],Q)
    identity[0]=(identity[0]-s['a0']**2)%Q
    assert not any(identity),'P is not the required polynomial root'
    mons=[tuple(x) for x in c['monomials']]
    assert len(set(mons))==len(mons) and (0,0) in mons
    assert all(isinstance(i,int) and isinstance(j,int) and i>=0 and j>=0 for i,j in mons)
    assert len(c['certificate'])==1
    row=c['certificate'][0];co=list(map(unhex,row['coefficients']))
    assert len(co)==len(mons)
    weights=[qbound**i*hi**(2*j) for i,j in mons]
    assert weights==list(map(unhex,c['weights']))
    norm=sum(abs(a)*w for a,w in zip(co,weights))
    assert norm==unhex(row['norm']) and norm<big_modulus,'row is not strictly short on the whole box'
    # Check every potentially nonzero h layer, not merely R(P(z),z).
    # Layers h^k for k>=power carry Q^k and vanish modulo Q^power.
    maxq=max(i for i,j in mons);Ppow=[[1]]
    for i in range(maxq):Ppow.append(multiply(Ppow[-1],P,big_modulus))
    checked_layers=[]
    for k in range(min(maxq,power-1)+1):
        coeffs={}
        for a,(i,j) in zip(co,mons):
            if i<k:continue
            scale=a*comb(i,k)*pow(Q,k,big_modulus)%big_modulus
            for e,b in enumerate(Ppow[i-k]):coeffs[e+j]=(coeffs.get(e+j,0)+scale*b)%big_modulus
        assert not any(coeffs.values()),'Taylor coefficient is not divisible by Q^power'
        checked_layers.append(k)
    # Original ek=N with N odd makes e,k odd, hence w and z=w^2 odd.
    # Test both possible q parities; no unproved q parity is imposed.
    parity=[sum(a for a,(i,j) in zip(co,mons) if i==k)%2 for k in range(maxq+1)]
    parity_values=[sum(a*pow(q,i,2) for a,(i,j) in zip(co,mons))%2 for q in (0,1)]
    assert parity_values==[1,1],'one-row parity contradiction failed'
    if 'parity_at_z_one' in c:assert parity==c['parity_at_z_one']
    gap=big_modulus.bit_length()-norm.bit_length()
    if norm<<gap>=big_modulus:gap-=1
    return {'certificate':path.name,'sha256':sha256(data).hexdigest(),'J':branch,
            'tau_range':[tmin,tmax],'r_range':[rmin,rmax],'K':K,'power':power,
            'both_original_endpoints_reconstructed':True,'signed_integer_q_height_checked':True,
            'P_identity_all_coefficients':True,'Taylor_h_layers_checked':checked_layers,
            'whole_box_norm_strictly_below_Q_power':True,'strict_margin_binary_exponent':gap,
            'original_w_odd_from_e_k_equals_odd_N':True,'R_q_1_mod2_coefficients':parity,
            'R_0_1_and_R_1_1_mod2':parity_values,
            'result':'NO_ORIGINAL_INTEGER_AXIS_IN_THE_DECLARED_PHASE_BAND'}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source-dir',required=True,type=Path)
    ap.add_argument('certificates',nargs='+',type=Path)
    args=ap.parse_args();wall,cpu=perf_counter(),process_time()
    s=reconstruct(args.source_dir);results=[check(p,s) for p in args.certificates]
    print(dumps({'independence':'Single file; standard library; no generator, group verifier, multirow rank or external local modules',
                 'fixed_input_sha256':PINS,'results':results,
                 'elapsed_wall_seconds':perf_counter()-wall,'cpu_seconds':process_time()-cpu},indent=2))

if __name__=='__main__':main()
