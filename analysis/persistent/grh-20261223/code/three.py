"""Here: python3 -I -B -S code/three.py
First round, original density kernel, all old labels and external charges.
"""
from collections import Counter
from fractions import Fraction as F
from math import ceil,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from marksum import a,groupfee,sq,native,charges,items,root
def old():
    X=10**7
    co=bytearray(X+1)
    for p in range(2,3163):
        if not co[p]:co[p*p::p]=bytes([1])*(1+(X-p*p)//p)
    H={}
    for p in range(7,X,12):
        if co[p]:continue
        d=3
        while (p-1)%(3*d)==0:d*=3
        if pow(9,d,p)==1 and pow(25,d,p)==1:
            def exact(z):
                t=d
                while t>1 and pow(z,t//3,p)==1:t//=3
                return t
            H[p]=exact(9),exact(25)
    assert list(H)==[7,19,163,487,1459,39367]
    print('old p h g',H)
    return H
def lines():
    for p,d in ((7,3),(19,9)):
        bad=Counter()
        for i in range(d):
            for j in range(d):bad[(3*9**i+25**j)%p]+=1
        assert bad[0]==d and len(bad)==p and set(bad[z] for z in range(1,p))=={(d-1)//2}
        print('p, fibre sizes zero and nonzero',p,bad[0],bad[1])
    # Every primitive homogeneous condition has conditional density at
    # least 1/d of the old zero line. Test both orientations over 3^a.
    checks=0
    for d in (3,9,81,243):
        # Choose one old graph X = hY in the centered variables.
        for h in (0,1,2,3,9):
            for s in (3,9,27,81,243,729):
                u=gcd(s,d)
                for t in range(s):
                    # With X=hY (mod d), both linear tests are a single
                    # multiple of Y modulo gcd(d,s). The factor s/u is
                    # supplied by the unconstrained lifts when s>d.
                    for flip,z in enumerate((h-t,1-t*h)):
                        g=gcd(z,u)
                        assert F(g,d)>=F(1,d)
                        if s<=27 and d<=9:
                            l=max(d,s)
                            count=sum((x-h*y)%d==0 and ((y-t*x) if flip else (x-t*y))%s==0
                                      for x in range(l) for y in range(l))
                            assert count*d*s==l*l*g
                        checks+=1
    print('line checks',checks)
def up(x,n=15):return ceil(x*10**n)
def terms(verbose=False):
    H=old()
    rest=sum(F(1,max(H[p])) for p in H if p>=163)
    t=charges(items(256,35))[0]
    G=t['G0']+t['Gi']+t['Gc']
    assert G==F(20404069047770824390129,15950735949418990474845684723364134912)
    p0=native()[0]
    assert p0==F(356423,10**9)+sq(F(1423**2+2639**2,10**12))
    assert groupfee[0]==F(38860,10**9) and a==F(1276043,10**9)
    main=sq(G)+p0+groupfee[0]+a
    if verbose:
        print('tail, prefix, z0, group, external x1e15',*(up(v) for v in (rest,sq(G),p0,groupfee[0],a)))
        print('new excluding residual x1e15',up(sq(F(3,4))*main))
    return rest,main
def bound(terms,T):
    rest,main=terms
    new=sq(F(3,4))*(main+T)
    h=rest+new
    assert new<F(17,100)
    def ratio(a,b):
        assert a>0
        return F(3,4)*(1-b)/(1-a) if a<=F(1,4) else 1-b/(4*a)
    r1=ratio(F(4,9)+h,F(1,3))
    r2=ratio(F(2,9)+h,F(1,9))
    r3=ratio(F(13,81)+h,F(0))
    assert r1<=r3 and r2<=r3<1
    return new,r1,r2,r3
def limit(inputs,W,D):
    def step(m):
        T=F(m,10**4)
        new,r1,r2,k=bound(inputs,T)
        return D-(1-k)*W+F(2,5)*T
    lo=0
    if step(0)>=F(1,25):return -1,up(step(0))
    hi=300
    assert step(hi)>=F(1,25)
    while hi-lo>1:
        m=(lo+hi)//2
        if step(m)<F(1,25):lo=m
        else:hi=m
    return lo,up(step(lo))
def run():
    lines()
    inp=terms(True)
    print('R x1e4, new and three ratios x1e15')
    for m in (0,6,10,30,50,80,100,200,300):
        print(m,*(up(v) for v in bound(inp,F(m,10**4))))
    for tag in sys.argv[1:] or ('tangent0_48_12_50','bonus_49_12_50'):
        z=(root/f'price{tag}.txt').read_text().splitlines()[-1].split()
        assert z[0]=='pay' and z[3]=='2'
        W=F(int(z[4]),10**15)
        D=sum(F(int(n),10**15) for n in z[4:9])+F(2,5)*a
        assert 0<=D-F(int(z[9]),10**15)<F(5,10**15)
        m,v=limit(inp,W,D)
        print('limit, final up x1e15',tag,m,v)
if __name__=='__main__':run()
