"""Here after CAPMOMENTS §4: python3 -I -B -S code/capmoments.py"""
from fractions import Fraction as F
from math import gcd,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import markedcap as mk
def read(k,root='code/receipts',scale=8):
    name='capmoments_' if scale==8 else 'capscale_'+str(scale)+'_'
    lines=(Path(root)/(name+k+'.csv')).read_text().splitlines()
    head=lines[0].split(',')
    if scale!=8:assert head.pop(0)=='scaled_'+str(scale)
    assert head[0]=='cap' and '_'.join(head[1:8])==k
    R,P,u,J,y,s,K,n,m=map(int,head[1:])
    assert (P,u,n,m)in {(137,4,1077838,70),(251,8,1077817,130)}
    out=[]
    assert len(lines)==5*(1+K)+1
    for j in range(5):
        t=[]
        for i in range(K+1):
            g,d,*v=lines[1+j*(K+1)+i].split(',')
            assert (int(g),int(d))==(j+1,i)and len(v)==3
            r=tuple(F(float.fromhex(x)) for x in v)
            assert all(x>=0 for x in r)
            t.append(r)
        out.append(tuple(zip(*t)))
    return out
def pool(a,b):
    # Descending ratios, capped at 1. Round weights DOWN and reprice exactly.
    D=2**40;v=[]
    for x,y in zip(a,b):
        v.append((x,y,1))
        while len(v)>1:
            t,u,m=v[-1];p,q,n=v[-2]
            if q==0 or t*q<=p*u:break
            v[-2:]=[(p+t,q+u,n+m)]
    z=[]
    for x,y,n in v:z.extend([D if not y else min(D,int(D*x/y))]*n)
    assert all(D>=x>=y>=0 for x,y in zip(z,z[1:]))
    return z,sum(2*(D-j)*D*x+j*j*y for j,x,y in zip(z,a,b))/(D*D)
def price(rows,verbose=True):
    allcols=[F()]*6
    for g,(a,b,c) in enumerate(rows,1):
        u,x=pool(a,b);v,y=pool(a,c)
        z=min(x,y,sum(b))
        vals=[sum(a),sum(b),sum(c),x,y,z]
        for i,t in enumerate(vals):allcols[i]+=t
        if verbose:
            print(g,*(ceil(t*10**18)for t in vals),''.join('+' if k==2**40 else '-' if k else '0' for k in v))
            print('y',g,*v)
    print('sum',*(ceil(t*10**18) for t in allcols))
def test(rows):
    # Direct lower sums for the ACTUAL threshold and multiplicities, including
    # first powers in ungrouped and grouped ranges. No floating arithmetic.
    mk.K=18;mk.factor.cache_clear()
    X,Y,Z=(mk.one(0)for _ in range(3))
    ns=nw=0
    for q in mk.fk.primes_upto(151):
        if q<=97:continue
        pr={p:int(p>=7)for p in mk.fk.primes_upto(q-1)if p!=2}
        w={}
        for v in list(range(3,1536,6))+[3*7**25,3**17*17,3*11**18*5,3*5**33,9*7**13*11**3]:
            if max(mk.fac(v),default=1)>=q:continue
            wt=F()
            for b in range(1,6):
                M=v*q**b
                if M>=4096 and gcd(2*M+1,105)==1:
                    wt+=F(1,q**b);nw+=1
            if wt:w[v]=wt
        assert any(sum(h*pr[p] for p,h in mk.fac(v).items())>=18 for v in w)
        ns+=len(w)
        x,y,z=mk.formula(w,pr,True)
        X=mk.plus(X,x);Y=mk.plus(Y,y);Z=mk.plus(Z,z)
    A,B,C=rows[0]
    for v,w in [(X[::-1],A[::-1]),(Z,B),(Y,C)]:
        assert all(r<=t for r,t in zip(mk.cum(v),mk.cum(w)))
    assert sum(Y)==sum(Z)
    print('check',ns,nw,3*len(X),ceil(sum(X)*10**18),ceil(sum(Y)*10**18))
def run(keys,root):
    for k in keys:
        print('run',k)
        r=read(k,root)
        if k=='105_137_4_12_7_2_18':test(r)
        price(r)
if __name__=='__main__':
    if sys.argv[1:]==['scale']:
        for a in (4,5):
            print('scale',a)
            price(read('1155_251_8_40_11_2_20',scale=a))
    elif len(sys.argv)>1:run(sys.argv[1:],'.work')
    else:run(['105_137_4_12_7_2_18','105_137_4_40_7_2_18','1155_251_8_40_3_2_20','1155_251_8_40_11_2_20','1155_251_8_40_29_2_20','15015_137_4_40_11_2_18'],'code/receipts')
