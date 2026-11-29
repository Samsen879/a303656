#!/usr/bin/env python3
"""Exact R6-P2 core certificate. Python standard library only; no factor search.

N0 is the original target. T is the unchanged R5 preserved-mod-8 candidate.
Output UNKNOWN is intentional for original row 7 and T rows 27,108.
"""
from math import gcd, isqrt
import json

def require(condition, message):
    if not condition:
        raise ArithmeticError(message)

N0 = 3**540 + 5**270 + 7986363
T = 28978314725157678253972410849588949433812568478843927481582759837940946707883586932288560329247785451780682121837764968178006163945079176751249906720350987333567423937728385438449100975285982746526348653528264908736917768847070335051564463706901367954323101
S = sorted((3**(5+18*u)+5**(200+9*v), 5+18*u, 200+9*v)
           for u in range(30) for v in range(19))
require(len(S)==len({s for s,_,_ in S})==570, 'actual phase labels')
L=S[-1][0]+1
U=min(3**545+5**200,3**5+5**371)
require(L<=N0<U and L<=T<U and N0!=T, 'literal targets and window')
require(N0%8==T%8==5, 'preserved mod 8')

def vp(n,p):
    require(n>0, 'positive residual required')
    e=0
    while n%p==0:
        n//=p; e+=1
    return e

def negative(n,q):
    return q>0 and q%4==3 and n%q==0 and gcd(q,n//q)==1

P=[p for p in range(3,884,4) if all(p%d for d in range(2,isqrt(p)+1))]
require(len(P)==78, '78 deterministically sieved/trial-proved primes')
profile=[[vp(N0-s,p) for p in P] for s,_,_ in S]
require(all(profile[i]==[vp(T-s,p) for p in P]
            for i,(s,_,_) in enumerate(S)), 'all 44,460 exact valuations')
require([i+1 for i,row in enumerate(profile[:19])
         if all(e%2==0 for e in row)]==[7,14,19], 'original prefix')

R7=N0-3**113-5**200
F=17608689
require(F==441*39929==2100**2+3633**2 and R7%F==0, 'exact norm-factor cancellation')
C=R7//F
require(len(str(C))==251 and C.bit_length()==832, 'original cofactor identity')
require(vp(R7,3)==vp(R7,7)==2, 'mandatory coordinate content 21')
q14=15723313745064646743067
require(S[6][1:]==(113,200) and S[13][1:]==(239,200), 'original ranks 7 and 14')
require(negative(N0-S[13][0],q14), 'original row 14 exact obstruction')
require(not negative(R7,q14), 'row 14 obstruction must not transfer to row 7')
a19=599897200366067856329526934199224695322220806134214082693321720455211399614784968069852428907134472952975626257745763245963297714
b19=286669866991340395471136606258910668277187414441475385063186268622794227145581448166532975043313964296564389381268813176748259071
require(S[18][1:]==(23,209) and N0-S[18][0]==a19*a19+b19*b19
        and gcd(a19,b19)==1, 'original row 19 primitive norm')

a=158110526018404596503580719949119114948445710908258787486668897764541687989782491795251380363399311544651982339514682581198169918
b=63082297733524905153478147502162045669111393679032586990597845360762605730605876354617396415547184700510457325993734615805681485
require(S[111][1:]==(203,245) and T-S[111][0]==a*a+b*b
        and gcd(a,b)==1, 'unchanged T, row 112 primitive norm')
Q=[7,11,23,47,59,67,107,167,179,191,211,239,347,911,983,
   1087,1091,1171,1511,1627,1723,1823,2087,2887,3851,4159,
   4591,19531,19927,31051,41887,114691,126079,2024387,
   822278851,13803165107,54356892671,64721580103,73727486596896487]
require([i+1 for i,(s,_,_) in enumerate(S[:111])
         if not any(negative(T-s,q) for q in Q)]==[27,108], 'complete earlier-rank exclusions')

# Actual positive countercontrol: Fermat failure and failed Euler attempts.
m=T-S[111][0]
require(pow(2,m-1,m)!=1 and vp(m,73)==1, 'positive but composite native residual')
require(all((pow(g,(m-1)//4,m)**2+1)%m!=0 for g in range(2,18)),
        'failed Euler attempts coexist with an exact positive witness')
require(not negative(9,3), 'dropping coprimality would falsely reject a square')

# The next inert prime separates the two panels; the mod-16 classes also differ.
require(S[175][1:]==(383,263) and vp(N0-S[175][0],887)==0
        and vp(T-S[175][0],887)==1, 'cutoff 887 boundary')
require(N0%16==5 and T%16==13, 'do not strengthen mod 8 to mod 16')
print(json.dumps({'status':'PASS','original_row7':'UNKNOWN',
 'original_phase_minimum_candidates':[7,19],
 'unchanged_R5_candidate_minimum_candidates':[27,108,112],
 'unchanged_R5_candidate_cannot_have_infinite_rank':True,
 'exact_shared_valuation_entries':44460,
 'strict_rank_separation':'h(N0) <= 19 < 27 <= h(T) <= 112',
 'no_probable_primality_used':True},indent=2))
