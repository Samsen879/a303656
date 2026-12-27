#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/summary.py code/receipts >.work/tables.txt"""
import sys
from pathlib import Path
from math import fsum, log
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit import read, mask_phi, cyclo_pairs, Q, E_BEG, P_END, D_END, THETA, GROUPS

path = Path(sys.argv[1])
pairs = list(cyclo_pairs(path/'cyclo.csv'))
model_d = [tuple(map(int,r.values())) for r in read(path/'model_d.csv')]
model_p = [(int(r['p_hi']),THETA.index(r['theta']),int(r['mask']),int(r['sign']),
            int(r['trials']),int(r['exact_q64']),int(r['observed']))
           for r in read(path/'model_p.csv')]

print('Odd d from 3 through D, ell>d. Signed=inert & negative. E models stop at 4e9.')
print('D group orders sum_d pairs e>=10 e>=30 e>=100 e>=1000 max_e ln_all inert signed ln_signed n_positive_d n_multi_d max_per_d E_rough E_exact E_inert E_signed exact_tail_bound')
for D in D_END:
    for j,name in enumerate(GROUPS):
        f = 1<<j
        ds = [i for i in range(3,D+1,2) if mask_phi(i)[0]&f]
        sub = [(d,p,e,k,z) for d,p,e,k,z in pairs if d<=D and mask_phi(d)[0]&f]
        signed = [(d,p) for d,p,e,k,z in sub if p%4==3 and z]
        c = Counter(d for d,p in signed)
        mod = [(s,q,r) for i,b,m,s,n,q,r in model_d if i<=D and f&m]
        # For each d, omit e>floor((4e9-1)/(2d)). Bound sum_{e>E} e^-2 by 1/E.
        tail = fsum(1/((4000000000-1)//(2*d)) for d in ds)
        print(D,name,len(ds),sum(ds),len(sub),
              *(sum(e>=n for d,p,e,k,z in sub) for n in (10,30,100,1000)),
              max((e for d,p,e,k,z in sub),default=0),
              f'{fsum(k*log(p) for d,p,e,k,z in sub):.6f}',
              sum(p%4==3 for d,p,e,k,z in sub),len(signed),
              f'{fsum(log(p) for d,p in signed):.6f}',
              len(c),sum(i>1 for i in c.values()),max(c.values(),default=0),
              f'{sum(r for s,q,r in mod)/Q:.6f}',
              *(f'{sum(q for s,q,r in mod if s>=i)/Q:.6f}' for i in (0,1,2)),
              f'{tail:.8f}')
print('index tails by model')
print('D group e_min observed E_rough E_exact inert E_inert signed E_signed')
for D in (2001,100000):
    for j,name in enumerate(GROUPS):
        f = 1<<j
        for emin in E_BEG:
            sub = [(d,p,e,k,z) for d,p,e,k,z in pairs if d<=D and mask_phi(d)[0]&f and e>=emin]
            mod = [(s,q,r) for i,b,m,s,n,q,r in model_d if i<=D and f&m and b>=emin]
            print(D,name,emin,len(sub),f'{sum(r for s,q,r in mod)/Q:.6f}',f'{sum(q for s,q,r in mod)/Q:.6f}',
                  sum(p%4==3 for d,p,e,k,z in sub),f'{sum(q for s,q,r in mod if s>0)/Q:.6f}',
                  sum(p%4==3 and z for d,p,e,k,z in sub),f'{sum(q for s,q,r in mod if s==2)/Q:.6f}')
print('inert primes through p_max, d <= p^(1-theta)')
print('p_max group theta observed E_equal signed E_signed')
for P in P_END:
    for j,name in enumerate(GROUPS):
        for k,t in enumerate(THETA):
            mod = [(s,q,a) for i,b,m,s,n,q,a in model_p if i<=P and b>=k and m&(1<<j)]
            print(P,name,t,sum(a for s,q,a in mod),f'{sum(q for s,q,a in mod)/Q:.6f}',
                  sum(a for s,q,a in mod if s==2),f'{sum(q for s,q,a in mod if s==2)/Q:.6f}')
print('max cumulative rounding errors',sum(r[4] for r in model_d)/Q,sum(r[4] for r in model_p)/Q)
print('top signed indices',sorted(((e,d,p) for d,p,e,k,z in pairs if z and p%4==3),reverse=True)[:12])
print('nonunit gcd all log, log excluding d=1',
      *(fsum(log(int(r['gcd9_25'])) for r in read(path/'cyclo.csv') if int(r['d'])>=lo) for lo in (1,3)))
