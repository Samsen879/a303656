"""Here: python3 -I -B -S code/occcheck.py | cmp - code/receipts/occcheck.txt"""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
from math import ceil,prod
R=Path(__file__).resolve().with_name("receipts")
S=2**80
T=10**18
def readocc(j,b):
    head,*vs,l=(R/f'occup_{j}_{b}.txt').read_text().splitlines()
    assert head==f'table {j} {b} '+{5:'10',20:'82024'}[j]
    assert len(vs)==81 and l.startswith('factor ')
    z=list(reversed([int(t.split()[1]) for t in vs]))
    assert [int(t.split()[0]) for t in vs]==list(range(80,-1,-1))
    assert min(z)>0 and all(a>=b for a,b in zip(z,z[1:]))
    return [F(a,S) for a in z],F(int(l.split()[1]),S)
def readcf(j,b):
    head,*v=(R/f'cofactor_{j}_{b}.txt').read_text().splitlines()
    assert head==f'cofactor {j} {b} '+{5:'10',20:'82024'}[j]+' 80 40'
    assert len(v)==40*b+1
    a=[];w=[]
    for i,row in enumerate(v):
        t,x,y=map(int,row.split())
        assert i==t and 0<=x<2**116 and 0<=y<2**116
        a.append(x);w.append(y)
    return a,w
def compare():
    j,b=5,4
    J=80*b;K=40*b
    base=defaultdict(F,{0:F(1)})
    occ=defaultdict(F);cf=defaultdict(F)
    joint=defaultdict(F,{0:F(1)})
    t=F(4,3)
    for q in (3,5,7,11,13,17,19,23,29,31):
        s=(q**b).bit_length()
        a,sub=defaultdict(F),defaultdict(F)
        for i,r in base.items():
            a[i]+=r
            n=max(1,(J-i+s-1)//s)
            for k in range(1,n):
                a[i+k*s]+=r*t/q**k
                occ[i+k*s]+=r*t/q**(2*k)
            a[J]+=r*t/(q**(n-1)*(q-1))
            occ[J]+=r*t/(q**(2*n-2)*(q*q-1))
        base=a
        for i,r in joint.items():
            sub[i]+=r;cf[min(K,i+s)]+=r*t/(q*q)
            # Truncate local W series beyond K, independently of i.
            for k in range(1,K//s+1):
                f=t*(q-t)/q**2 if k==1 else t*(q-1)/q**(k+1)
                sub[min(K,i+k*s)]+=r*f
            sub[K]+=r*t/q**(K//s+1)
        joint=sub
    v,l=readocc(j,b)
    x,w=readcf(j,b)
    errs=[S*(l-sum(base.values()))]
    for i,y in enumerate(v):errs.append(S*(y-sum(occ[k] for k in range(i*b,J+1))))
    for i in range(K+1):errs.extend((x[i]-S*cf[i],w[i]-S*joint[i]))
    assert min(errs)>=0 and max(errs)<100000
    print('small exact entries',len(errs),'max gap x2^80',ceil(max(errs)))
def sums():
    v,l=readocc(20,64)
    # q>=2^20, both sums of (1+I(q)/(q-1)) and 1/(q^2-1).
    assert l<66
    x=l;tail=0
    for j in range(20,41):
        x*=F(j,j-4)
        f=2*x/(j<<j)
        tail+=f*(1 if j<40 else F(5,2))
    assert F(20,2*17)<F(3,5)
    print('top>=20',ceil(tail*T))
    for k in (18,24,32,36,40,44,48,50,56,60,64,70,72,80):
        print('high',k,ceil(v[k]*T),ceil((v[k]+tail)*T))
    # Increasing steps for small q only. The first weight applies to all q.
    for steps in [((18,1),),((18,2),),((40,1),),
            ((18,1),(32,2),(40,8),(50,16),(64,64),(80,256)),
            ((40,16),(50,32),(64,128),(80,512))]:
        price=sum(v[i]*h for i,h in steps)+steps[0][1]*tail
        print('increments',*steps,'cost',ceil(price*T))
    return v,tail
if __name__=='__main__':
    compare()
    sums()
