# Fibre maxima via cyclic convolution of the two coset indicators (length p), exact by rounding + recount.
import os
CERTS=os.environ.get('ACP_CERTS','analysis/acp_wave2_2026_11_16/source/acp_packet/certs')
import json, sys, time
import numpy as np
prod={r['p']:r for r in json.load(open(CERTS+'/weights_B32768.json'))['rows']}
def maxN_fft(p,h3,h5,c):
    A=np.array([pow(3,c[0]+2*i,p) for i in range(h3)],dtype=np.int64)
    B=np.array([pow(5,c[1]+2*j,p) for j in range(h5)],dtype=np.int64)
    u=np.zeros(p); u[A]=1; v=np.zeros(p); v[B]=1
    assert u.sum()==h3 and v.sum()==h5          # distinct elements (orders are exact)
    N=np.fft.irfft(np.fft.rfft(u)*np.fft.rfft(v),n=p)
    R=np.rint(N); dev=float(np.abs(N-R).max()); assert dev<0.05, dev
    assert int(R.sum())==h3*h5
    z=int(R.argmax()); inB=np.zeros(p,dtype=bool); inB[B]=True
    exact=int(inB[(z-A)%p].sum()); assert exact==int(R[z])   # exact recount at the argmax
    return int(R.max()),dev
todo=json.load(open(sys.argv[1])); t0=time.time(); bad=[]; worstdev=0
for cs,p,h3,h5,mN in todo:
    e,dev=maxN_fft(p,h3,h5,(int(cs[0]),int(cs[1]))); worstdev=max(worstdev,dev)
    if e!=mN: bad.append((cs,p,h3,h5,mN,e))
print(sys.argv[1],'pairs',len(todo),'mismatches',bad,'max FFT deviation',worstdev,'secs',round(time.time()-t0,1))
raise SystemExit(1 if bad else 0)
