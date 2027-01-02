"""Here: bash code/subsetwalk.sh 236 7 30 1 0
Explore log-length pricing using a subproduct selection game. Floating diagnostics only.
"""
import sys,ctypes
from pathlib import Path
from math import log,exp,ceil
from functools import lru_cache
from time import process_time
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from scipy.optimize import linprog
from charged import S,G,exp2
from slackstep import recursion,indices,fk
pb=ctypes.c_void_p
compute=ctypes.CDLL('.work/subsetwalk.so').call
compute.argtypes=[ctypes.c_int]*3+[pb]*3
compute.restype=ctypes.c_double
def model(j,y,B,g,rev,signed=True):
    h=y*G+G//4
    H=j-y
    u=(exp2(j)-3*h)//G
    T,E,_=indices(j,j*G-h,u,1)
    free,sign=recursion(B,T,E)
    U=u*g
    rows=[]
    v=np.zeros(U+1);v[0]=1.
    w=0
    # tag for 3 deferred
    for p in fk.primes_upto(1<<18)[1:]:
        b=(p**g).bit_length()
        if p<=251:rows.append((b-1,b,2 if p<=31 else 1))
        c=(1/3 if p<=31 else 1)/(p-1)
        if p==3:w=b
        else:v[b:]+=v[:-b]*c
    last=(251**g).bit_length()
    first=last+int((257**g).bit_length()>last)
    for k in range(first,B*g+1):
        rows.append((k-1,k,0))
        if k>18*g:
            x=(k-1)/g
            c=(log(k/(k-1))+2.25*2**(-x/4)/(x*log(2)))/(1-2**(-x))
            a=1.
            t=v.copy()
            for i in range(1,U//k+1):
                a*=c/i
                t[i*k:]+=a*v[:-i*k]
            v=t
    # cost, keeping sign if 3 was absent
    z=np.zeros_like(v)
    for i in range(U+1):
        k=(U-i)//g
        z[i]=v[i]*(sign if signed else free)[k]/S
        if i>=w:z[i]+=v[i-w]*free[k]/(6*S)
    if rev:rows.reverse()
    p=np.asarray(rows,dtype='i')
    def call(f):
        w=np.zeros_like(v)
        a=compute(H*g,U,len(p),p.ctypes.data,f.ctypes.data,w.ctypes.data)
        assert abs(w@f-a)<1e-7
        return a,w
    return z,call
def go(j,y,b,g,rev,signed=True):
    z,call=model(j,y,b,g,rev,signed)
    goal=1e100
    W=[];u=np.ones(len(z))
    for c in (0,1/16,1/8,1/4,1/2,1):
        f=np.exp2(np.arange(len(z),dtype=float)*c/g)
        a,w=call(f)
        W.append(w)
        if a>0 and (v:=z@f/a)<goal:goal=v;best=f/a
    print('input j y B g rev col',j,y,b,g,rev,int(signed),'initial',goal,'cpu',round(process_time(),2))
    for i in range(351):
        a=linprog(z,-np.array(W),-np.ones(len(W)),method='highs-ds')
        if not a.success:print(a.message);break
        f=a.x
        value,w=call(f)
        W.append(w)
        if value>1e-11 and (v:=a.fun/value)<goal:
            goal=v;best=f/value
        if not i%50 or value>.99995:
            print('step',i,'low',round(a.fun,6),'hi',round(goal,6),'active',np.sum(f>0),'value',round(value,6),'cpu',round(process_time(),2))
        if value>.99995 or a.fun>.9999*goal:break
    print('end',j,y,b,g,rev,int(signed),goal,'terms',*[round(v,3) for v in best[::g]],flush=True)
if __name__=='__main__':
    args=list(map(int,sys.argv[1:]))
    for j,y,b,g,r in zip(*[iter(args)]*5,strict=True):go(j,y,b,g,r)
