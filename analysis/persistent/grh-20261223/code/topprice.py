"""Here: python3 -I -B -S code/topprice.py 10 3 1 16 38 138 247 248 249 347 348"""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rising import units,S,root,rows,sq,output,setup,out,plain
from divweight import combined,weights
from risegrid import sqdown,bound
tau=F(84,10**6)
mu=F(5001,10000)
radii=[1,3,5,7,9,11,13,15,17,21,25,31,65,101]

def data(mod):
    rec=list(rows(root/f'toploss_{mod}_16.csv'))
    ref=list(rows(root/'splitnorm_15015_251_16.csv'))
    assert rec[0]==['loss',mod,251,16,S,*radii]
    assert len(rec)==1+29+441-160
    groups=[]
    for r,s in zip(rec[1:],ref[1:len(rec)],strict=True):
        n=2 if r[0]=='prime' else 3
        assert r[:n]==s[:n] and (r[0]=='prime' or r[1]<30)
        line=r[n:]
        assert len(line)==len(radii) and all(x>=y>=0 for x,y in zip(line,line[1:]))
        groups.append([F(z,S) for z in line])
    assert all(r[:2]==['band',30] for r in ref[len(rec):])
    return groups+[[F(0)]*len(radii) for i in range(160)]
def compare(B,levels=1,mod=15015,show=False,scale=F(1)):
    orig=combined(B,tau,False)
    old=[F(0)]*31
    up=[F(0)]*31
    extra=[F(0)]*31
    assert abs(levels) in radii and levels<=17 and scale>=0
    if levels<0:
        dif=[F(0)]*radii.index(-levels)+[sq(scale)]
    elif scale:
        rl=radii[:radii.index(levels)+1]
        dif=[sq(scale)]
        assert len(rl)==(levels+1)//2
        for a,l in zip(rl[1:],rl):
            dif.append(scale*(a-l)/(sqdown(F(a)*scale)+sqdown(F(l)*scale)))
    else:dif=[]
    source=[data(mod)] if mod else [data(t) for t in (105,15015)]
    for (s,q,base),marked,*options in zip(units(),weights(B),*source,strict=True):
        e=bound(tau,F(B,q))
        t=sq(e);v=sq(bound(tau,F(1,q)))
        slope=min(t,(t-v)/(1-sqdown(F(1,B))))
        assert 0<=slope<=t
        y=min(base[0]*e,((t-slope)*sq(base[0])+slope*sq(marked))**2)
        old[s]+=y
        z=min(sum((x*sq(mu*u) for x,u in zip(dif,raw)),F(0)) for raw in options)
        extra[s]+=z*z
        up[s]+=y+z*(2*sq(y)+z)
    for a in (up,old):a[30]+=F(3610,10**12)
    assert old==orig and all((not scale or s<3 or s==30 or up[s]>old[s]) for s in range(31))
    if show:
        print('B levels scale sieve original extra together x1e18',B,levels,scale,mod,out(sum(old)),out(sum(extra)),out(sum(up)))
        print('extra',*(out(y) for y in extra[3:]))
        print('together',*(out(y) for y in up[3:]))
    return [F(out(y),10**18) for y in up]
def main(stop,B,R,m,*pairs):
    cost=compare(B,R,mod=0 if R<0 else 15015,show=True)
    print('stop split',stop,m)
    ctx,front,_,high=setup(stop,10**6)
    for k in pairs:
        output((ctx,front,cost,high),B,m,*divmod(k,100))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
