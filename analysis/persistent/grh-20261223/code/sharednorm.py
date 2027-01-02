"""Here: TMPDIR="$PWD/.work" python3 -I -B -S code/sharednorm.py | cmp - code/receipts/sharednorm.txt"""
from fractions import Fraction as F
from math import ceil, floor
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import scaledchain as sc
import toptilt

E=10**18
T=10**12
BANDS=(3,37,251,2**24,2**257)
NU=(3,*(2**k for k in range(18,49)),2**257)
assert len(NU)==33
def groups(l,h):
    return tuple(i for i in range(4) if max(l,BANDS[i])<min(h,BANDS[i+1]))

def bound(c,plans,weights,sm):
    # One term per paid row of (3678). The only new Y's are the first ten.
    old,prefix=sc.prefix(16)
    total=[sum(a) for a in zip(*weights.values(),strict=True)]
    terms=[]
    def add(d,v,S,g=None):
        S=tuple(S)
        assert v>=0 and S
        if not v:return
        h=max(F(total[i],weights[d][i]) for i in S)
        if g is None:g=tuple(sorted(set(j for i in S for j in groups(NU[i],NU[i+1]))))
        assert g and h>=1
        terms.append((g,v*h))
    assert len(sm)==10
    for q,price in sm.items():
        assert 3<=q<=31
        add('P',F(price[c][5],toptilt.N),[0],(0,))
    for s in range(2,35):
        l,h=sc.cuts[s:s+2]
        add('P',prefix[c][s]**2,sc.cover(l,h),groups(l,h))
    for a,l,h in zip((38860,1585083,1019090,722950,439286,5290136),
                     (0,1,4,7,11,15),(1,4,7,11,15,32),strict=True):
        add('A',F(a,10**9)**2,range(l,h))
    add('B',F('0.0002931')**2,range(4,32))
    add('R',F('0.008146564760')**2,[31])
    linear=sc.COMMON+sc.NEW
    for i,(mode,n,mask,*plan) in enumerate(plans):
        fee,entries=sc.inspect((0,1,0,2)[c],mask,list(map(int,plan)))
        part=F(int(n),10**8)
        assert mode=='plan' and len(entries)==242
        linear+=part*F(fee,10**28)
        for a,supp in entries:add('T'+str(i),part**2*F(a,10**28),supp)
    return terms,linear

def root(v):
    if v==0:return F(0)
    assert v>0
    return sc.root_above(v)

def ranges(q,w,cap):
    # No hypotheses on actual bridge distribution in this calibration.
    # g is the only allowed support of the contribution for the example column.
    # r-price from the block norm, b-price from the block inner product alone.
    assert 0<w<=q and root(q)<cap<F(1,5)
    u=floor((root(cap*cap-q+w)-F(1,10**24)-root(w))*T)
    assert u>0 and q+2*F(u,T)*root(w)+F(u,T)**2<=cap**2
    def check(j):
        b=F(j,T)
        x=5*b
        p=root(q) if x*q<=w else root(x*w)+root((1-x)*(q-w))
        return p+b<=cap
    # The exact envelope is increasing on [0,cap]. Assess the chosen endpoint again.
    a=0;z=floor(cap*T)+1
    assert check(a) and not check(z)
    while a+1<z:
        k=(a+z)//2
        if check(k):a=k
        else:z=k
    assert check(a)
    return u,a

def simultaneous(terms,c,q,d):
    # The four components in increasing true top. The rows in groups 1,2
    # use norms and the tiny component in group 0 uses an inner product.
    a=F('0.000915824368320')
    l=F('0.000001017270502340')+F('0.000094739910377378')
    inputs={'sift':F('.009224985196262247'),'nonzero':F('.008844915889698844')}
    if c==2:inputs.update({"delta":F('.010219584532649270'),"rough":F('.009345466458591618')})
    for key,m in inputs.items():
        u=sum(v for g,v in terms if 1 in g)
        v=sum(v for g,v in terms if 2 in g)
        z=sum(w for g,w in terms if 1 in g or 2 in g)
        assert max(u,v)<=z<=u+v and z<q and 0<u<v
        # At the unconstrained proportional allocation, the smaller block may saturate.
        x=z*a/(a+m)
        w=min(u,max(x,z-v))
        r1=root(w*a)+root((z-w)*m)
        cost=root(q+a+m+2*r1)
        loose=root(q)+root(a+m)
        save=floor((loose-F(2,10**24)-cost)*E)
        room=floor((d-l-cost)*T)
        assert room>0 and save>=0
        assert w<=u and z-w<=v
        print('joint',sc.PARITY[c],key,ceil(u*E),ceil(v*E),ceil(z*E),
              'squared',ceil((a+m)*E),'limit',ceil(cost*E),'room',room,'gain',save)
        if c==2 and key=='delta':
            for e in (1,2,3,4,5):
                extra=F(e,1000)
                w=min(u,max(z*a/(a+m+extra),z-v))
                p=root(q+a+m+extra+2*(root(w*a)+root((z-w)*(m+extra))))
                print('extra',e,'e-3','room',floor((d-l-p)*T))

def main():
    sm=toptilt.aggregate()
    new=toptilt.prices(sm)
    old,_=sc.prefix(16)
    original=(113728336161,127742921345,101611277926,109168110936)
    fixed=tuple(map(int,('44218646761201485','29870731475653407','41732370975645063','37215872576244893')))
    print('c fixed up e-18, modified Q up e-18, modified root up e-18, paid-root reduction down e-18')
    for block in sc.read_blocks():
        c,_,_,_,plans,weights=block
        cash,other,row=sc.rebuild(*block)
        terms,direct=bound(c,plans,weights,sm)
        assert direct==cash and ceil(direct*E)==fixed[c]
        adj=(new[c]-old[c])*F(sum(u[0]for u in weights.values()),weights['P'][0])
        q=sum(v for _,v in terms)
        assert q==other+row+adj and adj<0
        d=F(1,5)-F(fixed[c],E)+F(697,T)
        assert d*E==int(d*E)
        y=floor((d-root(q))*T)
        slack=floor((d-root(q)-F(y,T))*E)
        assert y>original[c] and slack>0 and (d-F(y+1,T))**2<q
        c0=sc.PARITY[c]
        print('cost',c0,fixed[c],ceil(q*E),ceil(root(q)*E),floor((root(q-adj)-F(1,10**24)-root(q))*E))
        print('test',c0,int(d*E),y,slack,y-original[c],len(terms))
        for g in ((0,),(1,),(2,),(3,),(0,1),(0,1,2),(1,2,3),(0,1,2,3)):
            w=sum(v for support,v in terms if set(g)&set(support))
            r,b=ranges(q,w,d)
            print('support',c0,''.join(map(str,g)),ceil(w*E),r,b)
            assert r>=y and b>=y
            if len(g)==4:assert q==w and r==b==y
        simultaneous(terms,c,q,d)
    allowance=F(873-175-697,T)-F(1,2**42)-F(1,2**46)-F(1,2**60)
    print('remaining slack down e-18',floor(allowance*E))
    assert allowance>F(758400,E)
    print('PASS')

if __name__=='__main__':main()
