"""Here: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I -B code/meanlength.py 236 7 30 13
Exploratory price of Jensen's lower bound using subset counts and lengths.
Floating point throughout. No output is a certificate.
"""
from math import prod,log2,comb
from pathlib import Path
import sys
from functools import cache
from time import process_time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from profilecover import np,linprog,small,S,G,indices,recursion,exp2
prec=8
def shapes(parts,h,upper=False,k=(),s=0.):
    if len(k)==len(parts):
        yield k,s;return
    l,r=parts[len(k)]
    for i,t in enumerate(r if upper else l):
        if s+t>h:break
        yield from shapes(parts,h,upper,k+(i,),s+t)
def group(l,r,h):
    p=[q for q in small() if 2**l<q<2**r]
    n=min(10 if not l else 45,(h+1)//max(1,l))
    if r<=18:n=min(n,len(p))
    lower=[sum(log2(q) for q in (p+[2**l]*(n+1))[:i]) for i in range(n+1)]
    upper=[sum(log2(q) for q in p[-i:]) if i and r<=18 else i*r for i in range(n+1)]
    return (lower,upper)
@cache
def dist(l,r,a,bits):
    n=bits*prec+1
    p=[q for q in small() if 2**l<q<2**r and bool(q==3)==a]
    # small primes up to 256, rest via exp
    w=np.zeros((min(22,bits//max(1,l)+1),n));w[0,0]=1
    v=np.zeros(n)
    for q in p:
        i=round(log2(q)*prec)
        if q<256:
            w[1:,i:]+=w[:-1,:-i]/(q-1)
        else:v[i]+=1/(q-1)
    if r>18 and not a:
        for i in range(prec*max(l,18),prec*r):v[i]+=1/(i+.5)
    if not a:
        q=w.copy()
        for k in range(1,len(w)):
            for i in reversed(range(k,len(w))):
                q[i]=np.convolve(q[i-1],v)[:n]/k
            w[k:]+=q[k:]
    return w
def test(j,y,B,split):
    b=[0,5]+([split] if split else [])+[B]
    cuts=list(zip(b,b[1:]))
    h=y*G+G//4
    u=(exp2(j)-3*h)//G
    H,E,_=indices(j,j*G-h,u,1)
    free,signed=recursion(B,H,E)
    t=u+3
    st=np.arange(t*prec+1)/prec
    w=np.array([[g[int(u-z)]/S if z<=u else 3.15*2**(z-u)+v for z in st] for g,v in [(signed,.475),(free,.95)]])
    parts=[group(l,r,j-y) for l,r in cuts]
    X=np.asarray([k for k,s in shapes(parts,j-y)],dtype=int)
    M=np.array([np.asarray(p[0])[X[:,i]] for i,p in enumerate(parts)]).T
    N=np.array([np.asarray(p[1])[X[:,i]] for i,p in enumerate(parts)]).T
    C=np.array([[float(comb(n,k)) for k in range(46)] for n in range(46)])
    d=(4./3)**X[:,0]*2.**np.sum(X[:,1:],axis=1)
    @cache
    def mass(k):
        if len(k)==1:
            z=dist(0,5,False,t)[k[0]]
            a=dist(0,5,True,t)[min(k[0],1)]
            p=np.convolve(dist(0,5,False,t)[max(k[0]-1,0)],a)[:len(st)]
            return np.array([z,p*(k[0]>0)])
        a=mass(k[:-1])
        q=dist(*cuts[len(k)-1],False,t)[k[-1]]
        return np.array([np.convolve(z,q)[:len(st)] for z in a])
    print('set',j,y,B,split,'u',u,'shapes',len(X),'cpu',round(process_time(),2))
    keys=[];price=[];cols=[]
    for k,lo in shapes(parts,t):
        c=np.prod([C[X[:,i],a] for i,a in enumerate(k)],axis=0)/d
        m=(c>0)
        if not np.any(m):continue
        f=np.array(k)/np.maximum(1,X[m])
        order=np.argsort(-f,axis=1)
        w1=np.take_along_axis(f,order,axis=1)
        gaps=np.take_along_axis(N[m]-M[m],order,axis=1)
        room=(j-y)-M[m].sum(axis=1)
        z=(f*M[m]).sum(axis=1)+(np.diff(np.minimum(np.cumsum(gaps,axis=1),room[:,None]),axis=1,prepend=0)*w1).sum(axis=1)
        p=(mass(k)*w).sum(axis=0)
        # constant if all d fit, and Jensen ramps ending in multiple possible places
        hi=sum(s[1][a] for s,a in zip(parts,k))
        for r in ([0] if hi<=t else [])+[t,t-2,t-6,t-12,t-24,t-36]:
            if r==0:
                cost=p.sum()
                v=c.copy()
            elif r<=lo+.01:continue
            else:
                cost=p@np.maximum(0,r-st)
                v=np.zeros_like(c)
                v[m]=np.maximum(0,r-z)*c[m]
            if cost<1e-18 or v.max()==0:continue
            keys.append((k,r));price.append(cost);cols.append(v)
    V=np.array(cols).T
    cost=np.maximum(np.array(price),V.max(axis=0)/1e5)
    print('matrix',V.shape,'cpu',round(process_time(),2),flush=True)
    out=[0];a=np.ones(len(cost));outset=set(out)
    for it in range(40):
        m=linprog(a,-(V[out]/cost),-np.ones(len(out)),method='highs-ds',
                  options={'time_limit':20.0,'primal_feasibility_tolerance':1e-6})
        if not m.success:print(m.message);break
        coeff=np.maximum(0,m.x)/cost
        err=V@coeff
        if err.min()>.99999 or (it and err.min()>.9 and np.argmin(err) in outset):
            print('value',cost@coeff/err.min(),'positive',sum(m.x>0),'tries',it+1,'used',len(out),'cpu',round(process_time(),2),flush=True)
            print('largest',*(str(keys[t])+'='+str(round(m.x[t],4)) for t in np.argsort(-m.x)[:10]))
            break
        prev=len(out)
        out.extend([t for t in np.argsort(err)[:min(200,np.sum(err<.99999))] if t not in outset])
        outset=set(out)
        if len(outset)==prev:print('numerical issue',err.min());break
    else:print('no convergence',err.min(),m.fun)
if __name__=='__main__':
    for a in zip(*[iter(map(int,sys.argv[1:]))]*4,strict=True):test(*a)
