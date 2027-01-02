"""Here after bash code/radialtwin.sh for 1,2,3:
python3 -I -B -S code/radialtwin.py check |cmp - code/receipts/radialtwin_check.txt
python3 -I -B -S code/radialtwin.py price |cmp - code/receipts/radialtwin.txt"""
from math import gcd,lcm,ceil
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from collections import Counter
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radial import invI,ds,fk,fac,tail,active,both,read,sqrt_hi
from rays import price as J
Z=10**18;Q=30000000
def same(s,x,y):
    return max((F(invI(gcd(15,gcd(x*y,t)))) for t in range(15)
                 if all(active(s,d*t) and gcd(2*d*t+1,15)==1 for d in (x,y))),default=F())
def data(s,small=False):
    p=Path('.work' if small else 'code/receipts')/('radialtwin_'+str(s)+('.small' if small else '.csv'))
    rows=p.read_text().splitlines()
    assert rows[1]=='d,i,numerator,terminal,diag,other'
    z=[tuple(map(int,r.split(','))) for r in rows[2:]]
    t,ops=read(s,small)
    assert [x[:4]for x in z]==t and all(0<=x[-1]<=x[-2] for x in z)
    return z
def tiny(s):
    att=Counter();cnt=0
    for v in range(1,65536,2):
        q=max(fac(v),default=1)
        if q<=97 or q>137:continue
        r=v
        while r%q==0:r//=q
        for i in range(1,56,2):
            if i*v>=512 and gcd(2*i*v+1,15015)==1 and active(s,i*v):
                cnt+=1
                a=F(1,invI(r)*v*(q-1))
                att[i,0]+=int(2**84*a)
                att[i,1]+=int(2**84*a/q)
    for i,l,g,t,v,w in data(s,True):
        assert v>=att[i,0] and w>=att[i,1]
    return cnt
def check():
    # Pilot true finite sums independent of the sieve recurrence.
    z=sum(tiny(s) for s in range(1,4))
    print("positive lower terms, columns",z,168,"PASS")
    n=0
    for e in range(1,1024,2):
        assert J(e)>=both(e)[0]>-1
        for c in ds(e):
            right=sum(J(t)-both(t)[0] for t in ds(c)[1:])
            assert c*invI(c)-sum(both(t)[0] for t in ds(e))<=right
            n+=1
    print("contact majorants",n,"PASS")
    cnt=Counter()
    for s in range(1,4):
        for x,y in product(range(1,56,2),repeat=2):
            if gcd(x,y)>1:continue
            z=same(s,x,y)
            cnt['impossible']+=z==0;cnt['discount']+=0<z<1
            for q in (101,103,107,109,113,127,131,149):
                for d in range(1,30,2):
                    hx=[];hy=[]
                    for a in (1,2,3):
                        m=q**a*d
                        hx.append(F(int(active(s,m*x) and gcd(2*m*x+1,15)==1),q**a))
                        hy.append(F(int(active(s,m*y) and gcd(2*m*y+1,15)==1),q**a))
                    A=sum(hx)/(q-1);B=sum(hy)/(q-1)
                    uv=sum(hx)*sum(hy)*invI(gcd(d,x*y))
                    assert uv<=z*min(A,B)+(1-z)*min(A,B,(A+B)/q)
                    cnt['tests']+=1
                    if x==y:
                        assert x==1 and sum(hx)*sum(hy)-sum(t*t for t in hx)<=2*A/q
                        cnt['same cofactor']+=1
    print("two multipliers and sign masks",sorted(cnt.items()),"PASS")
def price():
    for s in range(1,4):
        T={};L={};W={}
        for d,i,g,t,v,w in data(s):
            T[d]=F(v,2**84)+tail(F(t,2**52),Q,2,F(2),0)
            L[d]=F(w,2**84)+tail(F(t,2**52),Q,2,F(3),0)
            z=F(g,2**104)+tail(F(t,2**52)**2,Q,4,F(2),0)
            W[d]=(J(d)-both(d)[0])*z/(d*invI(d))**2
        print("s, equality and distinct at ratio 1 x1e18",s,ceil(T[1]*Z),ceil(2*L[1]*Z))
        print("J, near, small contacts, sum, norm(x1e15), norm incl mixed(x1e15)")
        R=F([0,483639456032706,630413999980905,549283309270499][s],Z)
        for j in (1,3,5,7,9,11,15,21,31,41,55):
            r=F()
            for x,y in product(range(1,j+1,2),repeat=2):
                if gcd(x,y)>1:continue
                c=same(s,x,y)
                v=min(T[x],T[y])
                r+=(c*v+(1-c)*min(v,L[x]+L[y]))/invI(x*y)/(x*y)
            assert r>=T[1]
            b=sum(W[i]for i in range(1,j+1,2))
            print(j,ceil(r*Z),ceil(b*Z),ceil((r+b)*Z),
                  ceil(sqrt_hi(r+b)*10**15),ceil(sqrt_hi(R+r+b)*10**15))
    print('outward rank and cofactor prices PASS')
if __name__=='__main__':{'price':price,'check':check}[sys.argv[1]]()
