"""Here: python3 -I -B -S code/stablepair.py | cmp - code/receipts/stablepair.txt"""
from pathlib import Path
from math import gcd
from fractions import Fraction as F
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk

# All bounds on the constants are one-sided.
def constants():
    t=F('.36')-F(3,1024)
    u=F('.361')+F(3,1024)
    assert t>F('.357') and u<F('.365')
    assert F('1.415')**2>2 and F('.351')*F('1.415')<F('.497')
    x=F('.36')-F('.857')/3-F(15,1024)
    assert x>F('.059')>F('.1616')*F('.365')
    assert F('.1616')*F('6.19')>1
    assert 1-(F('.361')/10000+F(6,1024))/F('.357')>F('.983')
    b=(2+5*F('1.415'))/F('.49')+11/(F('.49')*F('.357')*1024*F('.445'))
    assert b<30
    print('constants J',x,'row',x/u,'average',b)

def sample(l,m,ps):
    table=[]
    for p in ps:
        if p<=5 or p%4!=3 or (p-1)%m:continue
        y=(p-1)//m
        z=next(pow(b,y,p)for b in range(2,p)if pow(b,(p-1)//l,p)!=1)
        lkup={pow(z,j,p):j for j in range(m)}
        assert len(lkup)==m
        v=[lkup[pow(a,y,p)] for a in (3,5)]
        h,g=fk.periods(p)
        for t,w in zip(v,(h,g)):
            assert gcd(t,m)==gcd(m,(p-1)//(2*w))
        table.append((p,*v))
        if len(table)==40:break
    assert len(table)==40
    return table

def rows(l,m,batch,a):
    ps=[r[0] for r in batch]
    v=[r[a] for r in batch]
    # The first 12 positions are auxiliary. The others have separate, nonuniform costs.
    n=len(ps); R=list(range(12)); U=[h for h in range(m) if h%l]
    w=[1+p%101 for p in ps]; paid=tests=miss=drift=repaired=0
    for k in range(12):
        c=U[(k+3)%len(U)]
        t=[(c*x)%m for x in v]
        for i in range(n):
            if i<12 and k%2 and not v[i]%l:t[i]=1
            if i>=12 and (i+k)%6==0:t[i]=0 if k%3 else (t[i]+1)%m
        J=[i for i in R if v[i]*t[i]%l]
        A=sum(w[j]for j in J)
        assert A>0
        score=[]
        for i in range(n):
            val=0
            for j in R:
                if j==i:continue
                tests+=1
                e=any((v[i]-h*v[j])%m==0 and (t[i]-h*t[j])%m!=0 for h in range(m))
                if j in J:assert e==((t[i]*v[j]-v[i]*t[j])%m!=0)
                if e:val+=w[j];miss+=1
            score.append(val)
            if gcd(v[i],m)!=gcd(t[i],m):
                assert val>=A
                drift+=1
        D=sum(w[i]*score[i] for i in range(n))
        opt=min(sum(w[i] for i in range(n)if (t[i]-r*v[i])%m)for r in U)
        assert opt*A<=D
        if D:paid+=1
        if opt:repaired+=1
    return tests,miss,drift,paid,repaired

def sharp(m):
    # All 4-tuples of true and changed values, including changes in the auxiliary column.
    count=0
    for x,y,z,t in product(range(m),repeat=4):
        b=any((x-h*y)%m==0 and (z-h*t)%m for h in range(m))
        if gcd(y*t,m)==1:
            assert b==((x*t-y*z)%m!=0)
            if gcd(x,m)!=gcd(z,m):assert b
        if y==0 and x!=0:assert not b
        count+=1
    return count

if __name__=='__main__':
    constants()
    print('tuples',sum(map(sharp,(3,5,7,9,11))))
    ps=fk.primes_upto(100000)
    totals=[0]*5
    for l,m in [(3,3),(3,9),(3,27),(3,81),(5,5),(5,25),(7,7),(7,49),(11,11),(13,13),(17,17)]:
        batch=sample(l,m,ps)
        for a in (1,2):
            nums=rows(l,m,batch,a)
            totals=[x+y for x,y in zip(totals,nums)]
        print('level',l,m,'largest p',batch[-1][0])
    print('tests, hits, gcd errors, weighted cases, positive opt',*totals)
    print('PASS')
