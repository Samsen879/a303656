# Independent recomputation of G = gcd(prod_{h odd<B}(3^{2h}-1), prod_{h odd<B}(5^{2h}-1)) and comparison
import os
CERTS=os.environ.get('ACP_CERTS','analysis/acp_wave2_2026_11_16/source/acp_packet/certs')
# with the catalogue's G and its claimed factorization.
import json, time, gmpy2
from gmpy2 import mpz
t0=time.time()
def log(*a): print(round(time.time()-t0,1),'s',*a,flush=True)
d=json.load(open(CERTS+'/catalogue_B32768.json')); B=d['B']; Gc=mpz(d['G'])
# (1) claimed factorization reproduces G, factors are prime
prod=mpz(1)
for r in d['rows']:
    p=r['p']; assert gmpy2.is_prime(p,50); prod*=mpz(p)**r['e_in_G']
log('factorization product == G:',prod==Gc,'; max p =',max(r['p'] for r in d['rows']),'; digits of G =',len(d['G']))
def ptree(vals):
    while len(vals)>1:
        vals=[vals[i]*vals[i+1] if i+1<len(vals) else vals[i] for i in range(0,len(vals),2)]
    return vals[0]
P3=ptree([mpz(3)**(2*h)-1 for h in range(1,B,2)]); log('P3 bits',P3.bit_length())
P5=ptree([mpz(5)**(2*h)-1 for h in range(1,B,2)]); log('P5 bits',P5.bit_length())
R=P5 % P3; del P5; log('P5 mod P3 done')
G=gmpy2.gcd(P3,R); log('gcd bits',G.bit_length(),'; equals catalogue G:',G==Gc)
raise SystemExit(0 if (G==Gc and prod==Gc) else 1)
