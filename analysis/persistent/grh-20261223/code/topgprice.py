"""Here: python3 -I -B -S code/topgprice.py 10 3 16 105 38 146 248 249 348"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from topprice import root,S,rows,sqdown,sq,bound,tau,mu,radii,units,weights,setup,output,out,combined
@lru_cache(None)
def basis(B,H=38):
    assert H in (38,52)
    suffix='_52' if H==52 else ''
    name=f'divweight_{B}_1000000' if B else 'splitnorm_15015_251_16'
    a=list(rows(root/f'{name}.csv'))
    b=list(rows(root/f'topgrid_base_{B}{suffix}.csv'))
    off=1+bool(B)
    assert b[:off]==a[:off]
    values=[]
    for x,y in zip(a[off:],b[off:],strict=True):
        n=2 if x[0]=='prime' else 3
        assert x[:n]==y[:n]
        col=y[n:]
        assert len(col)==2*H+2 and min(col)>=0 and 0<=sum(col)-x[n]<(52*16+1)*32+1
        values.append((x[:n],F(x[n],S),[F(i,S) for i in col]))
    assert len(values)==470
    return values
@lru_cache(None)
def special(mod,H=38):
    suffix='_52' if H==52 else ''
    lines=list(rows(root/f'topgrid_crt_{mod}{suffix}.csv'))
    count=171 if mod==15015 else 310
    assert lines[0]==['loss',mod,251,16,S,*radii] and len(lines)==1+count*2
    other='_16' if mod==15015 else ''
    ref=list(rows(root/f'topcrt_{mod}{other}.csv'))
    assert lines[:1]+lines[1::2]==ref
    values=[]
    for t,v,(key,_,_) in zip(lines[1::2],lines[2::2],basis(0,H)[:count],strict=True):
        assert v[0]=='hist' and t[:len(key)]==key
        assert len(v)==2*H+3 and min(v[1:])>=0 and 0<=sum(v[1:])-t[len(key)]<=68*16+1
        values.append([F(z,S) for z in v[1:]])
    if mod==15015:
        assert H==52 and ref[-1][2]==256 and basis(0,H)[count][0][2]>256
        v=special(1155,H)
        return [list(map(min,x,y)) for x,y in zip(values,v)]+v[count:]
    return values
def estimate(B,q,a,d):
    h=bound(tau,F(B,q))
    z=sq(h)
    s=min(z,(z-sq(bound(tau,F(1,q))))/(1-sqdown(F(1,B))))
    return min(h*a,((z-s)*sq(a)+s*sq(d))**2)
def total(B,mod,report=True,alternatives=None,extras=None):
    H=52 if mod in (1155,15015) or extras is not None else 38
    W=combined(B,tau,False)
    check=[F(0)]*31
    pay=[F(0)]*31
    ex=[F(0)]*31
    group=F(0);sel=0
    for j,((s,q,_),(ix,a,A),(iy,d,D)) in enumerate(zip(units(),basis(0,H),basis(B,H),strict=True)):
        assert ix==iy
        orig=estimate(B,q,a,d)
        check[s]+=orig;pay[s]+=orig
        if j>=310:assert s==30;continue
        assert s<30
        bins=[estimate(B,q,x,y) for x,y in zip(A,D,strict=True)]
        reg=min(orig,sum(bins))
        V=[mu*x for x in (special(mod,H) if extras is None else extras)[j]]
        extra=sum(V)
        coarse=sq(reg*extra)
        fine=sum(sq(x*y) for x,y in zip(bins,V))
        mixed=min(coarse,fine)
        group+=reg+extra+2*coarse
        sel+=int(fine<coarse)
        if alternatives is not None:
            extra,mixed=alternatives(j,reg,bins,V,extra,mixed)
        ex[s]+=extra
        pay[s]+=reg-orig+extra+2*mixed
    for v in (check,pay):v[30]+=F(3610,10**12)
    assert check==W
    ans=[F(out(x),10**18) for x in pay]
    if report:
        print('B mod improved, base extra group(all q<=Q) charged(all) x1e18',B,mod,sel,out(sum(check)),out(sum(ex)),out(group),out(sum(ans)))
        print('bands total x1e18',*(out(y) for y in ans[3:]))
    return ans
def main(stop,B,m,mod,*pairs):
    cost=total(B,mod)
    print('stop split',stop,m)
    ctx,front,_,high=setup(stop,10**6)
    for k in pairs:output((ctx,front,cost,high),B,m,*divmod(k,100))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
