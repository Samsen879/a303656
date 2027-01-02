"""Here: python3 -I -B -S code/historymatch.py | cmp - code/receipts/historymatch.txt"""
from math import gcd,lcm,prod
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stablepair import sample,fk

def coefficients(n,b,d):
    x=F(b,n)
    return (1/(1-x),F(0)) if x<=d else (1/(1-d),(x-d)/(x*(1-d)))

def algebra():
    N=sharp=0
    for d in (F(1,4),F(1,2)):
        for n in range(1,49):
            row=[coefficients(n,k,d)for k in range(n+1)]
            for i in range(n+1):
                for j in range(i,n+1):
                    u,v=row[i];s,t=row[j]
                    for w in range(max(0,i+j-n),i+1):
                        diff=(w*abs(v-t)+(i-w)*abs(v-s)+(j-w)*abs(u-t)+(n-i-j+w)*abs(u-s))/(2*n)
                        assert diff==(j-w)*(u-t)/n<=F(j-w,n)/(1-d)
                        N+=1
                        sharp+=int(diff==F(j-w,n)/(1-d)>0)
    print('local kernels, sharp positive bounds',N,sharp)

def anchors():
    count=mass=coherent=unique=unequal=0
    primes=fk.primes_upto(300000)
    for l,E in ((3,3),(5,2),(7,2),(11,2)):
        m=l**E
        assert (F('.36')-F('.857')/l-F(15,1024))/F('.365')>F('.1616')
        A=sample(l,m,primes)[:12]
        cases=[]
        for k in range(1,E+1):
            t=l**k
            cases.extend((p,x,y,t)for p,x,y in sample(l,t,primes)
                         if all(p!=s[0]for s in A)and ((p-1)//t)%l)
        assert len(set(p for p,*_ in cases))==len(cases)
        weights=[p%37+1 for p,*_ in A]
        for axis in (1,2):
            U=[u for u in range(1,m)if u%l]
            for seed in range(8):
                S=U[(3+seed)%len(U)]
                w=[(a[axis]*S+(int(seed%2 and i in (4,7))))%m for i,a in enumerate(A)]
                J=[i for i,a in enumerate(A)if a[axis]*w[i]%l]
                T=sum(weights);Jmass=sum(weights[i] for i in J)
                assert Jmass>0
                loss=F(0);bad=[0]*len(A);small=set(U)
                for z,c in enumerate(cases):
                    p,t=c[0],c[-1];u=c[axis]
                    v=(u*S+int((z+seed)%7==0))%t
                    allowed={a for a in U if a*u%t==v}
                    fail=0
                    for i,r in enumerate(A):
                        err=any((u-h*r[axis])%t==0 and (v-h*w[i])%t for h in range(t))
                        if err:fail+=weights[i]
                        if i in J:
                            sv=w[i]*pow(r[axis],-1,m)%m
                            assert err==(sv not in allowed)
                            if err:bad[i]+=1+p%19
                        count+=1;unequal+=int(t!=m)
                    if 2*fail<=Jmass-1:
                        coherent+=1
                        small.intersection_update(allowed)
                    loss+=F(fail*(1+p%19),Jmass)
                assert small and min(bad[i]for i in J)<=loss
                mass+=sum(bad[i]for i in J);unique+=int(len(small)==1)
    print('pairs, unequal depths, low failure rows, unique alignments, weighted misses',count,unequal,coherent,unique,mass)
    assert unequal and unique and mass

def panel(n,c,primes,new,twists,z):
    # Work on the square of the common (possibly enlarged) period at each round.
    t=1;rows=[];cost={};states=0
    for l,k in sorted(fk.factorize(n).items()):
        now=t*l**k
        old=[0]*(now*now);fresh=[0]*(now*now)
        delta=F(1,4)if l<=31 else F(1,2)
        kap=1/(4*delta*(1-delta))
        for p in primes:
            A,B=twists[p]
            assert A%2 and B%2
            h,g=fk.periods(p)
            h//=gcd(h,A);g//=gcd(g,B)
            d=lcm(h,g)
            assert d>1 and n%d==0
            if max(fk.factorize(d))!=l:continue
            assert now%d==0
            arr=fresh if p in new else old
            a=[pow(3,A*(2*u+c[0]),p)for u in range(now)]
            b=[(z[p]-pow(5,B*(2*u+c[1]),p))%p for u in range(now)]
            ways=0
            for i,u in enumerate(a):
                for j,v in enumerate(b):
                    if u==v:arr[i*now+j]=1;ways+=1
            R=F(ways,now*now)*prod(F(4,3)if v<=31 else F(2)for v in fk.factorize(d)if v<l)
            cost[p]=(l,R/(1-delta),2*kap*R if p in new else 0)
        rows.append((l,t,now,delta,kap,old,fresh))
        t=now;states+=now*now
    assert set(primes)==cost.keys()
    suffix=None;omega={};both={}
    for l,t,now,delta,kap,old,fresh in reversed(rows):
        Y=[F(0)]*(t*t);omega[l]=F(0)
        for i,j in product(range(t),repeat=2):
            pos=[a*now+b for a in range(i,now,t)for b in range(j,now,t)]
            union=[k for k in pos if old[k] or fresh[k]]
            m=len(pos)
            P,Q=coefficients(m,len(union),delta)
            val=kap*F(sum(fresh[k]for k in pos),m)**2
            if suffix is not None:
                low=[suffix[k]for k in pos]
                omega[l]=max(omega[l],max(low)-min(low))
                val+=(sum(low)*P+sum(suffix[k]for k in union)*(Q-P))/m
            Y[i*t+j]=val
        suffix=Y
    return suffix[0],omega,cost,states

def compare(T,U,exception):
    v,_,C,_=T;w,omega,D,_=U
    paid=F(0)
    for p in exception:
        q,h,x=C[p];r,g,_=D[p]
        paid+=x+h*omega[q]+g*omega[r]
    assert v<=w+paid
    if not exception:
        assert v==w and T[1]==U[1] and C==D
    return paid

def histories():
    tests=points=hits=changed=relocated=0;example=None
    for n in (45,63,75,105):
        ps=[p for p in fk.inert_primes(7,2*n+1) if n%((p-1)//2)==0]
        for c in product(range(2),repeat=2):
            for a in range(3):
                z={p:(pow(3,2*a+c[0],p)+pow(5,2*(a+p%4)+c[1],p))%p
                   if a!=2 or p%5==1 else 0 for p in ps}
                new={p for p in ps if p>11}
                R={p:(11,13)for p in ps}
                T=panel(n,c,ps,new,dict.fromkeys(ps,(1,1)),z)
                U=panel(n,c,ps,new,R,z)
                compare(T,U,[])
                base=T[0]; tests+=1;points+=T[3]*2
                for p,v in [(7,(-11,13)),(31,(55,13)),(43,(77,13)),(11,(11,39))]:
                    if p not in ps:continue
                    A=panel(n,c,ps,new,{**R,p:v},z)
                    f=compare(T,A,[p]);g=compare(A,T,[p])
                    if A[0]!=base:
                        hits+=1
                        if p not in new:
                            changed+=1
                            if example is None:example=(n,*c,a,p,str(base),str(A[0]),str(f),str(g))
                    relocated+=int(T[2][p][0]!=A[2][p][0]);tests+=2;points+=A[3]
    print('history comparisons, states, price changes, old-only changes, top changes',tests,points,hits,changed,relocated)
    print('old modification, n c a p values and error bounds',*example)
    assert changed and relocated

if __name__=='__main__':
    algebra()
    anchors()
    histories()
    print('PASS')
