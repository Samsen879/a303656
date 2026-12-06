# Exact Haar maxN recomputation for every budget-relevant prime that the fast run took from the producer
import os
CERTS=os.environ.get('ACP_CERTS','analysis/acp_wave2_2026_11_16/source/acp_packet/certs')
import json, math, time
from fractions import Fraction as Fr
import numpy as np
UNIT=10**15
def up(fr): return -((-fr.numerator*UNIT)//fr.denominator)
rows=[r for r in json.load(open(CERTS+'/catalogue_B32768.json'))['rows'] if r.get('mod4')==3 and r['p']>3]
prod={r['p']:r for r in json.load(open(CERTS+'/weights_B32768.json'))['rows']}
def maxN_exact(p,h3,h5,c):
    A=np.array([pow(3,c[0]+2*i,p) for i in range(h3)],dtype=np.int64)
    B=np.array([pow(5,c[1]+2*j,p) for j in range(h5)],dtype=np.int64)
    cnt=np.zeros(p,dtype=np.int64); step=max(1,20000000//h5)
    for s in range(0,h3,step):
        cnt+=np.bincount(((A[s:s+step,None]+B[None,:])%p).ravel(),minlength=p)
    return int(cnt.max())
EXACT=4000000; t0=time.time(); checked=0; bad=[]; maxhh=0
for cs in ['00','01','10','11']:
    cert=json.load(open(CERTS+f'/nu_B16384_N45_c{cs}.json'))
    nu=np.array(cert['nu0'],dtype=np.int64);N0=cert['N0'];tot=int(nu.sum())
    tau=up(Fr(int(nu.max())*N0*N0,tot)/32768); c=(int(cs[0]),int(cs[1]))
    for r in rows:
        p,h3,h5=r['p'],r['h3'],r['h5']
        if h3*h5<=EXACT: continue
        mN=prod[p]['cls'][cs]['maxN']; w=Fr(mN,h3*h5)
        if set(prod[p]['supp'])&{3,5}:
            g3,g5=math.gcd(h3,N0),math.gcd(h5,N0)
            m=np.zeros((g3,g5),dtype=np.int64)
            for x in range(N0):
                for y in range(N0): m[x%g3,y%g5]+=nu[x,y]
            w=Fr(int(m.max())*g3*g5,tot)*w
        if up(w)<=tau: continue
        e=maxN_exact(p,h3,h5,c); checked+=1; maxhh=max(maxhh,h3*h5)
        if e!=mN: bad.append((cs,p,h3,h5,mN,e))
print('checked',checked,'pairs; max h3*h5',maxhh,'; mismatches',bad,'; secs',round(time.time()-t0,1))
raise SystemExit(1 if bad else 0)
