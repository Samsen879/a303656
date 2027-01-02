"""Here: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I -B code/profilecover.py 236 7 30 8
Exploratory floating-point LP. Never used for a proved bound.
"""
import sys
from math import prod,comb,log,exp,factorial
from pathlib import Path
from functools import cache
from time import process_time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from slackstep import S,G,indices,recursion,fk
from charged import exp2
import numpy as np
from scipy.optimize import linprog
@cache
def small():return fk.primes_upto(1<<18)[1:]
def costs(lower,upper):
    p=[q for q in small() if q>=lower and q<upper]
    w=np.zeros((46,2));w[0,0]=1.
    for q in p:
        w[1:,int(q==3):]+=w[:-1,:2-int(q==3)]/(q-1)
    if upper>2**18:
        a=log(max(lower-1,2**18))
        t=(log(log(upper)/a)+2.25*exp(-a/4)/a)/(1-exp(-a))
        v=np.array([t**i/factorial(i) for i in range(len(w))])
        w=np.array([np.convolve(q,v)[:46] for q in w.T]).T
    return w
def tables(j,y,b,step):
    mid=step<0;step=abs(step)
    h=y*G+G//4
    u=(exp2(j)-3*h)//G
    H,E,_=indices(j,j*G-h,u,1)
    free,signed=recursion(b,H,E)
    # one small group through 31, then bins of fixed width
    cut=[0]+list(range(5,b,step))+[b]
    lower=[];upper=[];density=[]
    for k,(a,z) in enumerate(zip(cut,cut[1:])):
        p=[q for q in small() if (1<<a)<q<(1<<z)][:55]
        n=10 if k==0 else min(45,(j-y)//a)
        if z<=18:n=min(n,len(p))
        if len(p)<n:p+=[2**a+1]*(n-len(p))
        lower.append([prod(p[:i]) for i in range(n+1)])
        if z<=14:
            r=[q for q in small() if (1<<a)<q<(1<<z)]
            upper.append([prod(r[-i:]) if i else 1 for i in range(n+1)])
        else:upper.append([1<<(z*i) for i in range(n+1)])
        if mid:
            u1=2**((a+z)//2) if k else 8
            lower[-1]=upper[-1]=[u1**i for i in range(n+1)]
        density.append(costs((1<<a)+1,1<<z))
    def patterns(bounds,T,w=1,key=()):
        if len(key)==len(bounds):
            yield key,w;return
        for i,t in enumerate(bounds[len(key)]):
            if t*w>T:break
            yield from patterns(bounds,T,w*t,key+(i,))
    P=[];R=[]
    for key,x in patterns(upper,1<<u):
        g=u-(x-1).bit_length()
        w=prod(density[t][m,0] for t,m in enumerate(key[1:],1))
        a,c=density[0][key[0]]
        P.append(key)
        R.append([(a+c)*w*free[g]/S,w*(a*signed[g]+c*free[g])/S])
    X=np.asarray([t for t,z in patterns(lower,1<<(j-y))],dtype='i')
    return np.asarray(P,dtype='i'),np.array(R),X,cut
def test(j,y,b,step):
    P,R,X,cut=tables(j,y,b,step)
    print('set',j,y,b,cut,'shapes',len(P),len(X),'cpu',round(process_time(),2),flush=True)
    if len(P)*len(X)>6*10**7:return
    C=np.array([[float(comb(n,k)) for k in range(46)] for n in range(46)])
    d=(4./3)**X[:,0]*2.**np.sum(X[:,1:],axis=1)
    M=np.ones((len(X),len(P)))
    for i in range(0,len(X),2048):
        for t in range(len(cut)-1):
            M[i:i+2048]*=C[X[i:i+2048,[t]],P[:,t]]
    M/=d[:,None]
    for k in (0,1):
        # Constraint generation. Rescale objective and inequalities to work at moderate precision.
        cost=R[:,k]
        out=[0];a=np.ones(len(P))
        for it in range(45):
            v=M[out]/cost
            m=linprog(a,-v,-np.ones(len(out)),method='highs-ds')
            if not m.success:print(m.message);break
            w=m.x/cost
            err=M@w
            if err.min()>.9999999:
                print('column',k,'value',round(cost@w/err.min(),7),'positive',sum(w>0),'tries',it+1,
                    'used',len(out),'cpu',round(process_time(),2),flush=True)
                break
            out.extend(np.argsort(err)[:min(3*len(P)//4+5,np.sum(err<.9999999))].tolist())
        else:print('no convergence',k,err.min(),m.fun)
if __name__=='__main__':
    args=list(map(int,sys.argv[1:]))
    for j,y,b,s in zip(*[iter(args)]*4,strict=True):test(j,y,b,s)
