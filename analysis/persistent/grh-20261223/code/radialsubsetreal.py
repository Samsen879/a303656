"""After bash code/radialrows.sh 1024 1025 3 1 and radialjumpreal.py, here:
python3 -I -B -S code/radialsubsetreal.py | cmp - code/receipts/radialsubsetreal.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod,gcd,ceil
from functools import cache
from itertools import combinations_with_replacement
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialjumpreal import first,read,local,DEN,fac,active,invI
from radialsubset import fk,weight,mu,k,data,K,R
@cache
def mode(l,a,b,h):
    c=mu(l,a)*mu(l,b)/data(l)[-1]
    t=K(l,a,b)
    assert c+R(l,a,b)==t and 0<min(c,t)
    h=k(l,1,a-1,b-1)*F(h,l+1)
    return (t/(weight(l,a)*weight(l,b))).as_integer_ratio(),(h/t).as_integer_ratio(),(h/c).as_integer_ratio()
def expand(terms):
    c=[1];d=1
    for a,b in terms:
        if not a:continue
        c=[b*x+a*y for x,y in zip(c+[0],[0]+c)]
        d*=b
    return c,d
def solve():
    head,rows,_,_=read('.work/radialrows_1024_1025_3_1.csv')
    assert head==[1024,1025,3]
    hist=Counter();state=defaultdict(Counter);n=Counter()
    for q in (101,127,211,241):
        B=prod(mu(l,0)**2/data(l)[-1]for l in fk.primes_upto(q-1)[1:])
        rec={}
        for p,h,g,_ in rows[q]:
            M,D,r=local(p,h,g,q);u=M
            while u%q==0:u//=q
            f=fac(u)
            v={l:first(p,l,hist)[1] for l in f}
            a=F(1,M*invI(u));b=F(u,M)*prod(mu(l,j)/mu(l,0) for l,j in f.items())
            rec[p]=M,u,f,v,a,b;hist['labels']+=1
        for p,t in combinations_with_replacement(rec,2):
            M,u,f,x,b,r=rec[p];N,v,g,y,c,s=rec[t]
            par=[z for z in (1,2,3) if active(z,M) and active(z,N)]
            if not par:continue
            hist['pairs']+=1
            G=gcd(u,v)
            if G==1:continue
            m=n0=1;parts=[];simple=[]
            for l in fac(G):
                h=0 if x[l] is None or y[l] is None else (l if x[l]==y[l] else -1)
                (a,d),f0,f1=mode(l,f[l],g[l],h)
                m*=a;n0*=d;parts.append(f0);simple.append(f1)
            if all(not a for a,d in parts):continue
            w=DEN*(1+(p!=t))
            for idx,base,terms in ((0,w*b*c*F(m,n0),parts),(1,w*r*s*B,simple)):
                coef,d=expand(terms)
                assert coef[0]==d
                for j,v0 in enumerate(coef[1:],1):
                    y0=base.numerator*v0//(base.denominator*d)
                    for z in par:
                        state[z,idx,j][p==t]+=y0
                        n[z,idx,j,p==t]+=1
    print('work',sorted(hist.items()))
    old=[s.split()for s in Path('code/receipts/radialjumpreal.txt').read_text().splitlines()]
    for z in (1,2,3):
        last=max(j for (y,idx,j)in state if z==y)
        def bounds(idx,j,diag=(True,False)):
            x=sum(state[z,idx,j][i]for i in diag)
            return F(x,DEN),F(x+sum(n[z,idx,j,i]for i in diag),DEN)
        v=[bounds(0,j)for j in range(1,last+1)]
        low=sum(x for x,y in v);high=sum(y for x,y in v)
        r,=[line for line in old if line[:2]==[str(z),'99']]
        assert low*10**27<int(r[5]) and high*10**27>=int(r[4])
        print('s degree all, constant on unmarked primes, all off-diagonal. x1e27 floor and ceiling')
        for j in range(1,last+1):
            a,b=bounds(0,j);c,d=bounds(1,j);e,f=bounds(0,j,(False,))
            assert b>=c and d>=0
            print(z,j,*[(ceil if i%2 else F.__floor__)(x*10**27) for i,x in enumerate((a,b,c,d,e,f))])
        print('s all',z,(low*10**27).__floor__(),ceil(high*10**27))
    print('PASS')
if __name__=='__main__':solve()
