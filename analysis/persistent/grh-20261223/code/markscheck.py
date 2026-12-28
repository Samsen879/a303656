"""Here: python3 -I -B -S code/markscheck.py test .work/marks_24_1_401_test.txt
Here: python3 -I -B -S code/markscheck.py table code/receipts/marks_56_4_401.txt
"""
from array import array
from bisect import bisect_left
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import ceil,gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairedsift import fk,mask
from allowold import phi
from blend import up,sq,root
S,T,M,Q=2**48,2**58,23,2**24
bands=[31,47,67,97,151,199,251,397,499,601,997,1999]
sigma=[0,7,12,25,45,75,115,200,330,500,800,1000,1000]
def rate(p):
    w=F(11) if p<=97 else F(2) if p<401 else F(5,4)
    s=F(sigma[bisect_left(bands,p)],1000)
    return w,s/(1+w*s)
@lru_cache(None)
def ratio(start,p,extra=0):
    if p<start:return F(0)
    if start!=101:return F(1)
    import curve
    if extra:
        data=(root/f'aux{extra}.txt').read_text().splitlines()[1].split()[1:]
        values=dict(zip(*[iter(map(int,data))]*2))
    else:_,values,_=curve.read(root/'curve.csv')
    return F(values[curve.boundary(p)],1000)
def parse(path):
    rows=[l.split() for l in Path(path).read_text().splitlines()]
    j,u,start,tiny,m,s,t,n=map(int,rows[0][1:])
    assert rows[0][0]=='setup' and (m,s,t)==(M,S,T) and (start==101 or start>=401)
    if rows[1][0]=='iid':
        assert 0<=int(rows[1][1])<=1000 and start==101
        rows.pop(1)
    extra=0
    if rows[1][0]=='extra':
        extra=int(rows.pop(1)[1])
        assert extra in (6,7)
    pair=rows[1][0] in ('pair','priority')
    if pair:
        assert 1<=int(rows[1][1])<=12 and start==101
        rows.pop(1)
    if rows[1][0]=='cap':
        assert 1<=int(rows[1][1])<1000 and start==101
        rows.pop(1)
    single=rows[1][0]=='single'
    if single:
        _,bucket,depth=rows.pop(1)
        assert start==101 and 0<=int(bucket)<=1000 and 1<=int(depth)<=20
    assert rows[1]==['gain','766374']
    groups=[];steps={};upper={};uniform={}
    for tag,*x in rows[2:]:
        v=tuple(map(int,x))
        if tag=='group':groups.append(v)
        elif tag==('cell' if single else 'step'):
            assert v[:-1] not in steps
            steps[v[:-1]]=v[-1]
        elif tag=='initial':init=v
        elif tag=='fixed':uniform[v[0]]=v[1]
        else:
            assert tag=='upper' and v[0] not in upper
            upper[v[0]]=v[1:]
    assert n==len(groups)
    P=[p for p in fk.primes_upto(521 if tiny else Q) if p>13]
    at=0
    for l,h,b,r,z in groups:
        g=P[at:at+r]
        assert (l,h)==(g[0],g[-1]) and (l**u).bit_length()==b==(h**u).bit_length()
        assert rate(l)==rate(h) and (l>=start)==(h>=start) and (l>31)==(h>31)
        if start==101:assert all(ratio(start,p,extra)==ratio(start,l,extra) for p in g if p<=100003) and ratio(start,h,extra)==ratio(start,l,extra)
        assert z==sum(-(-T//p) for p in g)
        assert r==1 or z<=T//128
        at+=r
    assert at==len(P)
    if single:
        assert len(steps)==(n if tiny else 1)*len({k[0] for k in steps})*24
        assert max(steps.values())==init[5]==steps[0,17,17,M,j*u]
    else:
        assert len(steps)==(n if tiny else 1)*3*24
        assert init[5]==steps[0,17,17,M,j*u,j*u]
    if pair:
        for c in (1,2,3):
            assert upper[c][0]<=uniform[c]
            upper[c]+=uniform[c],
    else:assert not uniform
    if not (single or pair) or not tiny:assert init[:3]==(44361,22545579,2880)
    assert init[4]>0
    total=F(1)
    for p in [3,5,7,11,13]:total*=1+F(4,3*(p-1))
    assert init[3]+init[4]==ceil(2**128*total)
    for c in (1,2,3):
        v,x=upper[c][:2]
        assert x==v+ceil(F(init[4]*init[5],S))
    print('grid',j,u,start,'groups prime-count states',n,at,len(steps),'PASS')
    return (j,u,start,tiny),groups,steps,init,upper
def table(path):
    (j,u,s,t),g,d,meta,y=parse(path)
    assert not t
    print('terminal and normalized omitted mass x1e15',up(F(meta[-1],S),15),up(F(meta[-2],2**128),15))
    for k in (1,2,3):
        w=F(y[k][1],2**128)
        print('parity',k,'W and root x1e15',up(w,15),up(sq(w),15))
def maximum(d,c,x,step=512):
    if c==0 or x>=2048:return 2*d
    bound=d
    for i in range(0,2048,step):
        e=i+step
        if e<=x:bound=max(bound,-((-d*4096)//(4096-e)));continue
        a=-((-d*4096)//(4096-i))
        b=-((-d*4096)//((4096-i)*(4096-e)))
        if b+2*c*x<=2*c*i:val=a-c*(i-x)**2
        elif b+2*c*x>=2*c*e:val=a+step*b-c*(e-x)**2
        else:val=a+(x-i)*b-((-b*b)//(4*c))
        bound=max(bound,val)
    return min(2*d,bound)
@lru_cache(None)
def tangent_slope(v,p):
    if v==-1:
        if p<=97:return F(2)
        from slopecert import wt
        w=wt(p)
        return F(next(k for k in range(1001,2001) if 1000*w*(2000-k)**2<=145*k*k),1000)
    return F(2) if p<=97 else F(v if v else 1600 if p<401 else 1550 if p<1001 else 1500 if p<3001 else 1480 if p<9974 else 1460,1000)
def test(path,expanded=None,rates=None,ratios=None,bonus=False,newcap=550,tangent=None,couple=False,cloned=0,selected=0,rect=False,shift=False,old=False,scale_mass=F(1)):
    (j,u,start,tiny),groups,steps,meta,yref=parse(path) if expanded is None else expanded
    assert (j,u,tiny)==(24,1,1) and start in (101,401)
    tags=dict(x.split() for x in Path(path).read_text().splitlines()[1:5] if x.startswith(('pair ','priority ','cap ','extra ')))
    if expanded is not None:tags={'extra':7,'cap':newcap,'priority':4}
    extra=int(tags.get('extra',0))
    if extra:
        f=(root/f'aux{extra}.txt').read_text().splitlines()
        mult=dict(zip((17,19,23),map(int,f[0].split()[2:])))
        zero={}
    cap=int(tags.get('cap',1000));priority='priority' in tags
    depth=int(tags.get('pair',tags.get('priority',0)));policies={}
    n=need=j*u
    if shift:
        import offset
        prices,_=offset.parse(root/'offset.txt')
        need+=1;n=need-(101**u).bit_length()
        plist=fk.primes_upto(521)
    L=n+1;A=L*L;size=A*(M+1)
    ctr=Counter()
    @lru_cache(maxsize=None)
    def move(b,v,t):
        return [min(n,x+v*b)*L+min(n,z+t*b) for x in range(L) for z in range(L)]
    def weighted(values,p,q,b,w,c,first):
        if not c:
            policies[p]=array('b')
        policy=policies[p]
        rate=-(-(q-1)*T//q)
        for m in range(M+1):
            prev=m*A;s=min(m+1,M)*A
            for a,d in zip(move(b,0,1),move(b,1,0)):
                cell=len(policy) if not c else first[0]
                def cost(t):
                    if not t:
                        assert cloned and p>97 and not twin
                        if residual:return 0
                        i0,j0=divmod(cell%A,L)
                        upper=max(0,b-gap)
                        return 2*left_table[label][s+min(n,i0+upper)*L+min(n,j0+upper)]
                    f,h=(a,d) if t>0 else (d,a)
                    u=abs(t);r=1<<(u-1)
                    price=((r-1)*values[prev+f]+values[s+f]+r-1)//r
                    return price+values[min(M,m+u)*A+h]
                if not c:
                    i,j=divmod(cell%A,L)
                    moves=[1]
                    if i!=j and m<M:
                        sign=1 if i<j else -1
                        for v in range(2,depth+1):moves.extend([v*sign,-v*sign])
                    if cloned and p>97 and not twin:moves.append(0)
                    best=min(moves,key=cost)
                    if not best:ctr['clone']+=1
                    policy.append(best);ctr['actions']+=best!=1
                w[cell]+=(-(-rate*cost(policy[cell])//T))
                first[0]+=1
    def jump(values,p,q,b,choose=False):
        K=1
        mx=max(values)
        while 2*(K+2)*mx>512*p**K:K+=1
        w=[512]*size
        for k in range(1,K+1):
            if k==1 and depth:
                weighted(values,p,q,b,w,not choose,[0]);continue
            r=(k+1).bit_length()-1
            a=F(2**(1+r),k+1)-1
            ratio=F(T*(q-1),q*p**(k-1))
            l=ceil(a*ratio);h=ceil((1-a)*ratio)
            for m in range(M+1):
                i=min(m+r,M)*A;o=min(m+r+1,M)*A;z=m*A
                for a in range(k+1):
                    # Shift the array by its inverse index map.
                    for t,x in enumerate(move(b,a,k-a)):
                        w[z+t]-=(-l*values[i+x]-h*values[o+x])//T
        ctr['op']+=1
        return w
    assert scale_mass in (1,F(3,2))
    source=[int((S>>37)*(8*Q if m==M else min((5<<m)*scale_mass,8*Q))) for m in range(M+1) for _ in range(A)]
    vertices=4 if couple else 3
    tables=[source]*(vertices*(2 if bonus else 1))
    gap=u*cloned;left_table=tables.copy();ncols=len(tables)
    for p,q,b,count,summ in reversed(groups):
        future=tables;tables=[]
        if shift:
            pp=[z for z in plist if p<=z<=q]
            assert len(pp)==count
            kept=T
            for z in pp:kept=kept*(z-1)//z
            scale=min(summ,T-kept)
        sequence=list(enumerate(future))
        if cloned and p>97:
            sequence=list(enumerate(left_table,ncols))+sequence
            left_table=[]
        for label,W in sequence:
            twin=label>=ncols
            residual=False
            color=(label%vertices)%3
            plus=W
            if bonus and p<=97:
                from restcurve import active
                assert p==q and count==1 and p in active
                k=active.index(p)
                f,g=future[label%vertices],future[label%vertices+vertices]
                def mix(j):
                    return [-(-((k+1-j)*a+j*z)//(k+1)) for a,z in zip(f,g)]
                j0=0 if label<vertices else k
                W,plus=mix(j0),mix(j0+1)
            V=jump(plus,p,q,b,label%ncols==0)
            residual=True
            if extra and p in mult:
                assert count==1
                if color==0:zero[p]=V.copy()
                else:V=[a-((a-v)*mult[p]//1000) for a,v in zip(zero[p],V)]
            w,lam=(rate if rates is None else rates)(p)
            def first(i):return max(1,ceil(F(need-i,b)))
            y=[F(1,(p-1)*p**(first(i)-1))*p if p>97 else F(0) for i in range(L)]
            if twin:
                def make(v,z):
                    return ((v+z)/2,F((v>=1)+(z>=1),2))
                y=[make(y[i],y[min(n,i+gap)]) for i in range(L)]
            G=[]
            @lru_cache(maxsize=None)
            def get(m,a,d):
                tau=scale_mass*2**m
                c=0 if m==M else int(S*p*lam/(tau*4096**2))
                if twin:(a,l),(d,r)=a,d
                x=(a+d)/2
                line=0
                if tangent is not None:
                    if couple:
                        if bonus:from combinedparam import slope
                        else:from jointparam import slope
                        v0=slope(p)
                    else:v0=tangent_slope(tangent,p)
                    def scaled(t):
                        if m==M:return v0*t
                        return phi(2*w*tau*t/(v0*p))*v0*v0*p/(4*w*tau)
                    if m!=M:
                        g=v0*x-p*(v0*v0-w*(2-v0)**2)/(4*w*tau)
                        line=max(-4096*S,ceil(S*(g-scaled(x))))
                else:
                    def scaled(z):return 2*z if m==M else phi(w*tau*z/p)*p/(w*tau)
                fee=scaled(x)
                if not twin:l=int(a>=1);r=int(d>=1)
                if p>=start and (l+r):
                    v=(r if color else 0)+(l if color==2 else 0)
                    if couple and (not twin or rect) and label%vertices==3:pay=scaled(F(l+r,2))-scaled(F(l,2))-scaled(F(r,2))
                    elif priority:pay=scaled(F(l+r,2))-scaled(F(l+r-v,2))
                    else:pay=F(v,l+r)*scaled(F(l+r,2))
                    fee-=(ratio if ratios is None else ratios)(start,p,extra)*F(cap,1000)*pay
                    if bonus:
                        assert tiny
                        fee-=F(1,10)*(1 if label%ncols<vertices else -F(11,5))*scaled(F(l+r,2))
                credit=0
                if shift and p>97:
                    off,gain=offset.val(prices,p)
                    fee-=F(off,10**6)*scaled(F(l+r,2))
                    if m!=M and p<q:
                        b0=F(off,10**6)+(F(1,10) if label<4 else -F(11,50))
                        bump=F(550*gain,10**6)
                        z0=label%4
                        c1=b0+(z0==2)*bump
                        c2=b0+(z0 in (1,2))*bump
                        c3=b0+(z0!=0)*bump
                        L0=w*tau
                        t=v0/2
                        def value(tau0,y0):return min(t*t,(L0*y0/tau0)**2)
                        def reach(c,y):return max(c*value(p,y),c*value(q,y))
                        if l and r:cut=reach(c3,1)+(c1+c2-2*c3)*value(q,F(1,2))
                        elif l or r:cut=reach(c1 if l else c2,F(1,2))
                        else:cut=0
                        save=max(0,min(value(q,x),t*t-w*(1-t)**2)-cut)
                        shiftmean=max(F(0),F(count*T,summ)-p)
                        credit=int(S*F(T-summ,T)*shiftmean*save/L0)
                dist=w*tau*x/p
                if old and m<M:
                    from oldparam import take,sigma
                    removed=take(p)
                    alt=ceil(4096*(dist+F(removed,2*p)))
                    rest=ceil(S*sigma(p)*removed**2/(4*p*tau))
                    dist+=F(removed,p)
                else:alt=rest=0
                return c,ceil(4096*dist),ceil(S*fee),line,credit,alt,rest
            D=[]
            for m in range(M+1):
                for a,d in product(y,y):
                    c,x,h,line,credit,alt,rest=get(m,a,d)
                    k=len(G);z=max(0,V[k]-W[k])
                    val=maximum(z,c,x,256 if shift else 512) if p>31 else -((-4*z)//3)
                    if old and p>31 and rest:val=min(val,maximum(z,c,alt,256)+rest)
                    if tangent is not None and p>97:val=max(val,2*z+line)
                    G.append((-(-(h+val)*summ//T)))
                    if shift:D.append(-(-(h+val-credit)*scale//T))
            W=[x+y for x,y in zip(W,D if shift else G)]
            for r in range(2,count+1):
                if max(G)<=1024:
                    W=[x+64 for x in W];break
                v=jump(G,p,q,b);m=-((-2*summ)//r)
                G=[-((-m*x)//T) for x in v]
                W=[x+y for x,y in zip(W,G)]
            for m in (0,3,8,16,21,23):
                for i,z in ((0,n),(0,0),(n//2,n//4),(n,n)):
                    a=W[m*A+i*L+z]
                    assert steps[label,p,q,m,i,z]==a,(label,p,q,m,i,z,a,steps[label,p,q,m,i,z])
                    ctr['check']+=1
            (left_table if twin else tables).append(W)
    if cloned:
        assert ctr['clone']==selected
        print('kept splits',selected,'PASS')
    if bonus:assert tables[:vertices]==tables[vertices:]
    print('direct transfers',ctr['op'],'sampled outputs',ctr['check'],'PASS')
    import marksinitial
    if depth:print('nonuniform moves',ctr['actions'])
    if expanded is not None:return tables,ctr['actions']
    marksinitial.check(tables,meta,yref,start,cap=cap,pair=depth>0,priority=priority,extra=extra)
if __name__=='__main__':
    mode,*paths=sys.argv[1:]
    assert mode in ('test','table')
    for f in paths:(test if mode=='test' else table)(f)
