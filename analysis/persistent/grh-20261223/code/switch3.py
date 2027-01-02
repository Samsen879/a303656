"""Here: python3 -I -B -S code/switch3.py many_48_12_50 tangent0_48_12_50 combined_47_12_50 bonus_49_12_50
Cost of each of the three initial states. Fractions, all sqrt upwards.
"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from three import bound,terms,up
from intersections import a,b,sq,groupfee,root,cuts,native,common,support0
from closecheck import close
from fixedcaps import table,V
from orient import data
import slopeparam,combinedparam
def make():
    inp=terms()
    base=common()
    U,sm,P,x=base
    alt=close()
    orig=table(root/'past.txt')
    fixed=table(root/'pastfixed.txt')
    price=[list(map(int,r.split())) for r in (root/'no3old.txt').read_text().splitlines()[3:]]
    assert len(price)==17
    for s,t in zip(price,fixed):
        assert s[:2]==t[:2] and s[4]==t[8] and 0<s[6]<=s[4]
        assert s[6]==(min(s[4:6]) if t[1]<=20000 else s[4])
    active=data(256,20);bare={}
    lbl=tot=0
    diff=F(0)
    for row in csv.DictReader(open(root/'no3_256_2_20.csv')):
        z={k:int(v) for k,v in row.items()}
        s=z['slice']
        assert s==len(bare)+2 and z['total']==active[s]['labels'] and 0<z['G']<=active[s]['G']
        assert 0<z['labels']<=z['total']
        lbl+=z['labels'];tot+=z['total']
        full=P(2,s,s+1)
        bare[s]=min(full,P(0,s,s+1)+sq(F(z['G'],V)))
        diff+=full**2-bare[s]**2
    print('slices count all zero no3, full minus no3 squared price x1e15 floor',len(bare),tot,lbl,int(10**15*diff))
    assert len(bare)==18
    return inp,base,alt,orig,fixed,price,bare
def val(ctx,tag,c,j,W,check,mix=F(0),report=True,override=None,lift=0,highrow=None,kernel=None,front=None,split=0,goal=None,reprice_half=False,native_cap=None,gate=None,outer_bill=None):
    inp,base,alt,orig,fixed,price,bare=ctx
    U,sm,span,x=base
    w=combinedparam if tag.startswith(('combined','clone','rect')) else slopeparam
    m=[0]+[w.weight(cuts[i]) for i in range(1,30)]+[w.weight(2**24+1)]
    assert m[1]==m[30]==1 and all(m[s]==w.weight(cuts[s+1]-1) for s in range(1,30))
    M=[max(m[min(i,30)] for i in g) for g in support0]
    assert min(m[1:])>=1
    assert all(w.sigma(t[0]+1)==w.sigma(t[1])>=0 for t in price)
    def old(T,k):return sum(w.sigma(t[1])*F(t[k],V) for t in T)
    if tag.startswith('combined_old_'):
        from oldparam import replace
        assert c==2
        fixed,price=replace(fixed,price)
    Oo=old(orig,6+c);Of=old(fixed,6+c);Or=old(price,6) if c==2 else Of
    assert Or<=Of<=Oo
    p0,p1=native()
    def P(i,k):return span(c,i,k)
    F0=sq(sm[c])+p0
    pp=[0,0]+[P(s,s+1) for s in range(2,30)]
    U0=[0,0,p1]+[U[s] for s in range(3,31)]
    mode=0
    def pay(h,l,O,row):
        # In the lifted row, l replaces h on signed entries. The unsigned ones always cost full price.
        assert 0<h<=l<=1 and (c==2 or h==1 or kernel is not None)
        B=O*l+Or*(1-l)
        def factor(d):
            if c!=2 or d>=11 or (mode and d>=mode):return F(1)
            return l if mode else h
        def z(i=6,k=12):return sq(sum(t*factor(d) for d,t in enumerate(row) if i<=d<k))
        def pre(s):
            if c!=2 or l==1 or s not in bare:return pp[s]
            return sq(l*pp[s]**2+(1-l)*bare[s]**2)
        tail=F(0) if mode==6 else U0[30]
        v=[0,F0]+[pre(s)+U0[s] for s in range(2,30)]+[P(30,35)+tail+z()]
        main=sum(y*t*t for y,t in zip(m,v))
        p=[sq(sum((m[i]*v[i])**2 for i in g)) for g in support0[:3]]
        for g,(i,k) in zip(support0[3:],[(6,7),(7,8),(8,12)]):
            p.append(P(g[0],g[-1]+1)+tail+z(i,k))
        extra=sum(t*(t*y+2*f) for t,y,f in zip(groupfee,M,p))
        high=max(M[2:])*b*b+2*b*sq(sum((t*y+f)**2 for t,y,f in zip(groupfee[2:],M[2:],p[2:])))
        return h*W,main,extra,high,B
    assert [up(v) for v in pay(F(1),F(1),Oo,x[c][check[0]])]==check[1:]
    if native_cap is not None:
        x0,x1=native_cap
        assert 0<=x0<=p0 and 0<=x1<=p1
        p0,p1=x0,x1
        F0=sq(sm[c])+p0
        U0[2]=p1
    if front is not None:
        # At and below slice 29 the full prices are disjoint. Use only proved improvements.
        small,terms0=front
        assert 0<=small[c]<=sm[c]
        F0=sq(small[c])+p0
        for i in range(2,30):
            assert 0<=terms0[c][i]<=pp[i]
            pp[i]=terms0[c][i]
        bare={i:min(v,pp[i]) for i,v in bare.items()}
    if override is not None:
        # The half-period estimates can cover additional types at a higher fee.
        assert len(override)==len(U0)==31 and (reprice_half or override[30]==U0[30])
        for i in range(3,31 if reprice_half else 30):
            assert 0<=override[i] and (reprice_half or override[i]<=U0[i])
            U0[i]=override[i]
    row=alt[c][j]
    if lift:
        from closecheck import exact
        assert 6<=lift<=11
        mode=lift
        row=alt[c][38][:mode]+exact(4)[38][mode:] if mode<11 else alt[c][38]
        if c==0:assert mode==6
        if highrow is not None:
            assert len(highrow)==12 and min(highrow[6:])>0
            row=highrow
    def val0(r):
        T=F(r,10**4)
        if kernel is not None:
            from kernel3 import dec
            main,cases,W0=kernel
            assert not mix and c in (1,2) and F(0)<=W0<=W
            assert (c==2 and not W0) or (c==1 and W0 and lift in (0,6))
            if split:
                from roundmass import bound as mass_bound
                return mass_bound(pay,main,cases,T,W0,W,Of,row,split,gate,outer_bill)
            ratios=dec(main,cases,T)
            vals=[F(2,5)*(a+T)+sum(pay(h,l,Of,row))+(1-h)*W0 for h,l in ratios]
            return tuple(h for h,l in ratios),vals
        hs=bound(inp,T)[1:] if c==2 else (F(1),)*3
        vals=[F(2,5)*(a+T)+sum(pay(h,h if k==2 else F(1),Of,row))
              +(mix*(1-h)*W if k<2 else 0) for k,h in enumerate(hs)]
        return hs,vals
    if goal is not None:return val0(goal)
    z=val0(0)[1]
    if max(z)>=F(1,25):lo=-1
    else:
        lo=0;hi=(301 if c==2 or kernel is not None else 1801)
        while hi-lo>1:
            t=(lo+hi)//2
            if max(val0(t)[1])<F(1,25):lo=t
            else:hi=t
        assert a+F(lo,10**4)<=F(1,5)
    H,Y=val0(max(lo,0))
    if lo>=0:assert max(Y)<F(1,25)
    if report:print('pay',tag,c,up(Of),up(Or),*(up(t) for t in z),lo,*(up(t) for t in H),*(up(t) for t in Y))
    return lo,H,Y
def run(tags):
    ctx=make()
    print('tag c Of Or, 3 cases with R zero, admissible R x1e4 (-1 fails), 3 ratios, 3 totals at R (else 0), all other x1e15')
    for tag in tags:
        rec=(root/(tag+'.txt')).read_text().splitlines()[0].split()
        assert f'_{rec[1]}_{rec[2]}_{rec[3]}' in tag and int(rec[4])==0
        found=False
        for line in (root/('price'+tag+'.txt')).read_text().splitlines():
            if not line.startswith('pay '):continue
            j,k,c,*v=map(int,line.split()[1:])
            assert j==int(rec[1]) and k<=j and c in (1,2,3)
            val(ctx,tag,c,j,F(v[0],10**15),[k]+v[:5])
            found=True
        assert found
if __name__=='__main__':run(sys.argv[1:])
