#!/usr/bin/env python3
"""Independent generalized-CRT audit, avoiding the producer's involution solver."""
import argparse, hashlib, json, time
from pathlib import Path
from math import gcd,isqrt


def valuation(n,p):
    assert n>0
    e=0
    while n%p==0:n//=p;e+=1
    return e


def identity(n):
    return {'bits':abs(n).bit_length(),'sha256_hex':hashlib.sha256(format(n,'x').encode()).hexdigest()}


def direct_crt(T,m,tau,J,K):
    a=26*pow(3,m-tau)*J
    b=2*pow(3,tau)*K
    g=gcd(a,b)
    assert (-2*T)%g==0
    v=(T+a*((-2*T//g)*pow(a//g,-1,b//g)%(b//g)))%(a*(b//g))
    assert (v-T)%a==0 and (v+T)%b==0
    return v,a*(b//g)


def audit(c):
    m=22610;F,G,H=c['F'],c['G'],c['H']
    assert H==F*G and gcd(F,G)==gcd(H,78)==gcd(H,c['N'])==gcd(c['N'],3)==1
    assert gcd(H,c['C'])==gcd(H,c['Omega'])==1
    dmax=c['S']//c['t0']
    assert pow(3,4732)*G<=c['t1']<pow(3,4733)*G
    assert pow(3,4729)*G<=dmax<pow(3,4730)*G
    maxV=isqrt(c['Omega'])
    assert 26*H*pow(3,11305)>maxV
    assert 26*H*pow(3,22610-4732)>maxV
    # Prescribed supplied divisor; no search of C or R and no inherited core.
    gr,gi=340019,173798;h=gr*gr+gi*gi
    assert h==145818665165 and c['C']%h==0
    nr=c['u']*gr+c['v']*gi;ni=c['v']*gr-c['u']*gi
    assert nr%h==ni%h==0
    dr,di=nr//h,ni//h
    ur,vi=dr*gr+di*gi,di*gr-dr*gi
    L,T=10*ur-24*vi,24*ur+10*vi
    if T<0:L,T=-L,-T;ur,vi=-ur,-vi
    assert ur*ur+vi*vi==c['C'] and ur%2 and vi%4==2
    assert c['L0']<L<c['L1']<0<T
    assert T*c['t0']>c['t0']**2-13*c['S']
    assert T*c['t1']<c['t1']**2-13*c['S']
    assert valuation(T,3)==0 and gcd(T,H)==1
    rows=[]
    for name,tt,ll in [('arithmetic_anchor',c['T'],c['L']),('physical_native_circle',T,L)]:
        nu=valuation(tt,3)
        candidates=[]
        for label,tau,J,K,eligible in [('F',nu,F,G,nu<=4732),('G',m-nu,G,F,nu<=4729)]:
            if not eligible:continue
            v,modulus=direct_crt(tt,m,tau,J,K)
            assert modulus==26*H*pow(3,m-nu)
            assert modulus>maxV
            in_height=0<v<=maxV
            exact_aux=v*v-tt*tt==52*c['S']
            entry={'J':label,'tau':tau,'V':identity(v),'modulus':identity(modulus),
                   'global_positive_circle_height':in_height,'actual_auxiliary_square':exact_aux}
            if exact_aux:
                assert (v-tt)%26==(v+tt)%2==0
                dd,ts=(v-tt)//26,(v+tt)//2
                de=pow(3,m-tau)*J;tk=pow(3,tau)*K
                assert dd%de==ts%tk==0
                e,k=dd//de,ts//tk
                assert e>0 and k>0 and e*k==c['N']
                entry['exact_ek_N']=True
                if name=='arithmetic_anchor':
                    assert (v,dd,ts,e,k)==(c['V'],c['d'],c['t'],c['e'],c['k'])
                    assert label=='F' and tau==3124
            candidates.append(entry)
        if name=='physical_native_circle':assert all(not r['global_positive_circle_height'] for r in candidates)
        rows.append({'control':name,'nu':nu,'candidates':candidates})
    # The split binary quadratic has discriminant4 and exactly the cofactor
    # product, checked independently at the original arithmetic control.
    tau,nu=3124,3124;aa=13*F*pow(3,m-tau-nu);bb=G*pow(3,tau-nu);mod=aa*bb
    epsilon=(1+aa*((-2)*pow(aa,-1,bb)%bb))%mod
    assert (epsilon-1)%aa==(epsilon+1)%bb==0
    assert (epsilon*epsilon-1)%mod==0
    qA=(epsilon*epsilon-1)//mod;qB=-2*epsilon;qC=mod
    assert qB*qB-4*qA*qC==4
    z=c['T']//(2*pow(3,nu));w=c['V']//(2*pow(3,nu))
    assert (epsilon*z-w)%mod==0
    kk=(epsilon*z-w)//mod
    assert qA*z*z+qB*z*kk+qC*kk*kk==c['N']
    ec=(epsilon-1)//aa;kc=(epsilon+1)//bb
    assert bb*kc-aa*ec==2
    assert (ec*z-bb*kk,kc*z-aa*kk)==(c['e'],c['k'])
    return {'status':'PASS','controls':rows,'split_form_discriminant':4,'cofactor_map_determinant':2,
            'original_ek_N_kept':True,'new_global_uniqueness_claimed':False,
            'unresolved':'all native negative-circle points and original coupled square/stock existence'}


def main():
    ap=argparse.ArgumentParser();here=Path(__file__).resolve().parent
    ap.add_argument('--constants',type=Path,default=here.parent/'source_audit/reconstructed_constants.json')
    ap.add_argument('--output-dir',type=Path,default=here)
    args=ap.parse_args();w,cpu=time.perf_counter(),time.process_time()
    c={k:int(v,16) for k,v in json.loads(args.constants.read_text()).items()}
    assert hashlib.sha256(format(c['U'],'x').encode()).hexdigest()=='484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf'
    result=audit(c);result.update(wall_seconds=time.perf_counter()-w,cpu_seconds=time.process_time()-cpu)
    args.output_dir.mkdir(parents=True,exist_ok=True);out=args.output_dir/'stock_crt_independent_receipt.json'
    out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':main()
