# Remaining gap: large primes whose producer bound is <= tau (so they became placeholders)
import os
CERTS=os.environ.get('ACP_CERTS','analysis/acp_wave2_2026_11_16/source/acp_packet/certs')
# but whose trivial bound rho(g3,g5)/H is > tau. Count them and their cost.
import json, math
from fractions import Fraction as Fr
import numpy as np
UNIT=10**15
def up(fr): return -((-fr.numerator*UNIT)//fr.denominator)
rows=[r for r in json.load(open(CERTS+'/catalogue_B32768.json'))['rows'] if r.get('mod4')==3 and r['p']>3]
prod={r['p']:r for r in json.load(open(CERTS+'/weights_B32768.json'))['rows']}
EXACT=4000000; todo=[]
for cs in ['00','01','10','11']:
    cert=json.load(open(CERTS+f'/nu_B16384_N45_c{cs}.json'))
    nu=np.array(cert['nu0'],dtype=np.int64);N0=cert['N0'];tot=int(nu.sum())
    tau=up(Fr(int(nu.max())*N0*N0,tot)/32768)
    for r in rows:
        p,h3,h5=r['p'],r['h3'],r['h5']
        if h3*h5<=EXACT: continue
        rho=Fr(1)
        if set(prod[p]['supp'])&{3,5}:
            g3,g5=math.gcd(h3,N0),math.gcd(h5,N0)
            m=np.zeros((g3,g5),dtype=np.int64)
            for x in range(N0):
                for y in range(N0): m[x%g3,y%g5]+=nu[x,y]
            rho=Fr(int(m.max())*g3*g5,tot)
        bound=up(rho*Fr(prod[p]['cls'][cs]['maxN'],h3*h5)); trivial=up(rho/max(h3,h5))
        if bound<=tau and trivial>tau:
            # largest admissible maxN T with up(rho*T/(h3h5))<=tau
            todo.append((cs,p,h3,h5,prod[p]['cls'][cs]['maxN']))
print(len(todo),'pairs; sum h3*h5 =',sum(t[2]*t[3] for t in todo),'; distinct primes',len({t[1] for t in todo}))
json.dump(todo,open('todo_pairs.json','w'))
