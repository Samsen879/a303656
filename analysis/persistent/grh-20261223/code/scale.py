"""Exploratory only, NumPy. Here: python3 -I -B code/scale.py"""
from math import log
import numpy as np
N=1000000
sieve=np.ones(N+1,bool);sieve[:3]=False;sieve[4::2]=False
for p in range(3,1001,2):
    if sieve[p]:sieve[p*p::2*p]=False
ls=np.flatnonzero(sieve);x=np.log(ls)
L=log(2)
step=.25
t=np.arange(x[-1]+step,160,step)
XX=np.r_[x,t]; ax=len(x)
# integrate prime densities dlogx/logx for missing primes
count=np.r_[np.ones(ax),np.exp(t)*step/t]
H=np.where(XX<log(32),4/3,1.)
I=np.where(XX<log(32),4/3,2.)
def G(s):
    a=np.exp(XX*(s-1));b=np.exp(XX*(s/2-1))
    D=np.log1p(I*((a+2*b/(1-b))/(1-a)))
    return np.cumsum(D*count)-D*count+np.log(H)-2*np.log(np.expm1((1-s/2)*XX))
ss=np.r_[np.arange(0,.1,.0025),np.arange(.1,.5,.01),np.arange(.5,1,.05)]
bands=np.r_[np.log([3,5,37,101,1009,9974,10**5,10**6]),np.arange(14.,160.,1.)]
idx=np.minimum(np.searchsorted(XX,bands),len(XX)-1)
idx=np.unique(idx)
cost=np.array([np.logaddexp.reduceat(G(s)+np.log(count),idx) for s in ss])
print('number of primes',len(ls),'extensions use approximate density')
for j in [37,50,64,80,96,112,128,144,160,192,224,256,300,384,448,512,768,1024,1536,2048,4096,8192]:
    m=cost-ss[:,None]*j*L;a=np.min(m,axis=0); peak=np.argmax(a)
    rate=np.logaddexp.reduce(a)
    print('%4d  log2 E %.3f    cost %.2e    top log %.2f    headroom(log2 in .003) %.3f'%(j,rate/L,np.exp(rate),XX[idx[peak]],(log(.003)-rate/2)/L))
print('sample q bands, minimum D bits for E^.5<.0005')
for k,i in enumerate(idx):
    if k>17 and k%5:continue
    cut=(cost[1:,k]-2*np.log(.0005))/ss[1:]/L;z=np.argmin(cut)
    print(k,round(XX[i],2),int(np.ceil(cut[z])),ss[1+z].round(3))
