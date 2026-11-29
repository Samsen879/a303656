#!/usr/bin/env python3
"""Independent complete fixed-T replay, using only the Python standard library.

No root-core import; axes are generated multiplicatively and panel primes
by an independent sieve. This script does not classify original N0 row 7.
The full R5 JSON is retained only to verify its exact original byte hash;
only its negative_partial data are used for fixed-T certificates.
"""
from pathlib import Path
from math import gcd, isqrt
import hashlib
import json
import sys

if not __debug__:
    raise SystemExit('Refusing -O: run this certificate replay without optimization.')

def require(ok, why):
    if not ok:
        raise ArithmeticError(why)

HERE=Path(__file__).resolve().parent
SOURCE_SHA256='a8a8f41c672d26111bfc198e5be9aa514781355933b08c8177e121a886671d48'
raw=(HERE/'all_570_r5_native.json').read_bytes()
require(hashlib.sha256(raw).hexdigest()==SOURCE_SHA256,'original R5 byte hash')
r5=json.loads(raw)
ext=json.loads((HERE/'all_570_extensions.json').read_text())
require(ext['schema']=='R6-P2-fixed-T-extensions-v1','extension schema')
require(ext['source_R5_original_sha256']==SOURCE_SHA256,'extension provenance')

N0=3**540+5**270+7986363
T=28978314725157678253972410849588949433812568478843927481582759837940946707883586932288560329247785451780682121837764968178006163945079176751249906720350987333567423937728385438449100975285982746526348653528264908736917768847070335051564463706901367954323101
require(r5['N0_definition']=='3**540+5**270+7986363','original N0 definition')
require(int(r5['negative_partial']['target'])==T==int(ext['target']),
        'fixed T binding: no shifted or substitute target')
require(T!=N0 and T%8==N0%8==5,'distinct targets, preserved mod 8')

# Independent multiplicative construction of the complete phase quadrant.
first=[]
current=3**5
stride=3**18
for u in range(30):
    first.append((current,5+18*u))
    current*=stride
next_first=current
second=[]
current=5**200
stride=5**9
for v in range(19):
    second.append((current,200+9*v))
    current*=stride
next_second=current
rows=sorted((x+y,c,d) for x,c in first for y,d in second)
require(len(rows)==len({s for s,c,d in rows})==570,'570 distinct actual shifts')
lower=rows[-1][0]+1
upper=min(next_first+second[0][0],first[0][0]+next_second)
require(lower<=T<upper and lower<=N0<upper,'complete positive ordinary phase domain')
M=[T-s for s,c,d in rows]
require(all(m>0 for m in M),'all 570 T residuals positive')

is_prime=bytearray([1])*884
is_prime[0]=is_prime[1]=0
for p in range(2,isqrt(883)+1):
    if is_prime[p]:
        for j in range(p*p,884,p):
            is_prime[j]=0
panel=[p for p in range(3,884,4) if is_prime[p]]
require(len(panel)==78,'78 independently sieved inert primes')

def valuation(n,p):
    require(n>0 and p>=2,'valuation input')
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

def unitary_nonnorm(m,q):
    return m>0 and q>0 and q%4==3 and m%q==0 and gcd(q,m//q)==1

def trial_prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

# Rebuild the 372 original panel exclusions and compare every valuation.
base={}
compared=0
for rank,(s,c,d) in enumerate(rows,1):
    for p in panel:
        v=valuation(M[rank-1],p)
        require(v==valuation(N0-s,p),f'exact panel mismatch at rank {rank}, p={p}')
        compared+=1
        if v%2 and rank not in base:
            q=p**v
            require(unitary_nonnorm(M[rank-1],q),'base valuation gives unitary obstruction')
            base[rank]=q
require(compared==44460 and len(base)==372,'complete original base exclusions')

# Check every original additional certificate at T, never at N0.
old_extra={}
for item in r5['negative_partial']['negative_witnesses']:
    rank=int(item['rank'])
    require(1<=rank<=570 and rank not in base and rank not in old_extra,
            'distinct original extra rank')
    if 'unitary_divisor' in item:
        q=int(item['unitary_divisor'])
    else:
        p=int(item['prime'])
        e=int(item['valuation'])
        require(p%4==3 and trial_prime(p),'deterministic original prime certificate')
        require(e%2==1 and valuation(M[rank-1],p)==e,'original exact odd valuation')
        q=p**e
    require(unitary_nonnorm(M[rank-1],q),f'original T obstruction at rank {rank}')
    old_extra[rank]=q
require(len(old_extra)==165,'165 original extra certificates')
old_negative=set(base)|set(old_extra)
old_unknown=sorted(set(range(1,571))-old_negative)
require(len(old_negative)==537 and len(old_unknown)==33,'original 537/33 counts')
require(old_unknown==r5['negative_partial']['remaining_ranks'],'all original unknown ranks')

# Six genuinely new negative certificates. Each literal exponent pair is checked.
new_negative={}
for item in ext['new_nonnorms']:
    rank=int(item['rank'])
    q=int(item['unitary_divisor'])
    require(rank in old_unknown and rank not in new_negative,'new negative rank')
    require(rows[rank-1][1:]==(int(item['c']),int(item['d'])),'new negative true label')
    require(unitary_nonnorm(M[rank-1],q),f'new obstruction at unchanged T, rank {rank}')
    require((N0-rows[rank-1][0])%q!=0,
            'actual target-separation control: this new factor must not transfer to N0')
    new_negative[rank]=q
require(set(new_negative)=={30,62,69,225,348,507},'all six new exclusions')
negative=old_negative|set(new_negative)
require(len(negative)==543,'543 certified nonnorm rows')

# Two literal primitive representations, entirely independent of factor/PRP data.
positive={}
for item in ext['positive_norms']:
    rank=int(item['rank'])
    require(rank in old_unknown and rank not in negative and rank not in positive,
            'distinct positive rank, disjoint from all exclusions')
    require(rows[rank-1][1:]==(int(item['c']),int(item['d'])),'positive true label')
    a,b=int(item['a']),int(item['b'])
    require(a>=0 and b>=0 and a*a+b*b==M[rank-1],
            f'literal identity at unchanged T, rank {rank}')
    require(gcd(a,b)==1,'literal primitive coordinates')
    positive[rank]=(a,b)
require(set(positive)=={112,157},'both original R6 T positive certificates')

unknown=sorted(set(range(1,571))-negative-set(positive))
require(len(unknown)==25 and unknown==ext['expected_unknown_ranks'],'complete 25-row unknown list')
require(len(negative)+len(positive)+len(unknown)==570,'disjoint exhaustive status accounting')
first_positive=min(positive)
minimum_candidates=[rank for rank in range(1,first_positive+1) if rank not in negative]
require(minimum_candidates==[27,108,112]==ext['expected_phase_minimum_candidates'],
        'full earlier-row accounting for minimum rank')

print(json.dumps({
    'status':'PASS',
    'target_T':str(T),
    'source_R5_original_sha256':SOURCE_SHA256,
    'scope':'minimum among c=5+18u,d=200+9v with u,v nonnegative, ordered by actual shifts',
    'no_root_core_imported':True,
    'original_N0_used_as_panel_reference_only':True,
    'all_phase_rows':570,
    'panel_inert_primes':78,
    'exact_valuations_compared':compared,
    'original_base_nonnorms':len(base),
    'original_extra_nonnorms':len(old_extra),
    'original_total_nonnorms':len(old_negative),
    'original_unknown_ranks':old_unknown,
    'new_nonnorm_ranks':sorted(new_negative),
    'new_negative_factors_do_not_divide_corresponding_N0_residuals':True,
    'total_certified_nonnorms':len(negative),
    'primitive_norm_ranks':sorted(positive),
    'unknown_ranks':unknown,
    'minimum_rank_candidates':minimum_candidates,
    'unknown_does_not_mean_nonnorm':True,
    'no_probable_primality_or_factor_search':True,
},indent=2))
