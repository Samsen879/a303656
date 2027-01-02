"""Here: python3 -I -B -S code/pairray.py | cmp - code/receipts/pairray.txt"""
import sys
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac

def rev(x):
    return x[:1]+x[:0:-1]

def conv(x,y):
    m=len(x)
    v=[0]*m
    for i,u in enumerate(x):
        for j,t in enumerate(y):
            v[(i+j)%m]+=u*t
    return v

def jacobi(p,m,w,a):
    # Direct a-variable count using the additive sum and product classes.
    roots={pow(w,b,p):b for b in range(m)}
    u=[0]+[roots[pow(t,(p-1)//m,p)] for t in range(1,p)]
    J=[1]+[0]*(m-1) # first variable at total 1
    for k in range(2,a+1):
        # Split off x_k and rescale the first k-1 when x_k != 1.
        freq=[0]*m
        for t in range(2,p):
            freq[(u[t]+(k-1)*u[p+1-t])%m]+=1
        # At x_k=1 recover the first k-1 variables of sum zero by subtraction.
        allways=(p-1)**(k-1)//m
        zero=[allways]*m
        for t in range(1,p):
            b=(k-1)*u[t]
            for j,v in enumerate(J):
                zero[(j+b)%m]-=v
        assert min(zero)>=0
        J=[x+y for x,y in zip(conv(J,freq),zero)]
        assert sum(J)*p==(p-1)**k-(-1)**k
        if p<25 and k<=3:
            test=[0]*m
            for values in product(range(1,p),repeat=k):
                if sum(values)%p==1:
                    test[sum(u[t] for t in values)%m]+=1
            assert test==J
    n=p**((a-1)//2)
    c,r=divmod(sum(J)-n,m)
    assert r==0
    Y=[x-c for x in J]
    assert all(x%a==int((b+a*u[a])%m==0) for b,x in enumerate(J))
    return Y,u[a]

def check(Y,n,a,slots,pairshift):
    m=len(Y)
    s=(a-1)//2
    assert sum(Y)==n**s and sum(i*x for i,x in enumerate(Y))%m==0
    assert conv(Y,rev(Y))==[n**(2*s)]+[0]*(m-1)
    assert sum(x*x for x in Y)==n**(2*s)
    for p,w,sgn in slots:
        P=p**a
        root=pow(w,p**(a-1),P)
        assert pow(root,m,P)==1
        for b in range(m):
            t=(sgn*b)%m
            val=sum(x*pow(root,(b*i)%m,P) for i,x in enumerate(Y))%P
            j=a*(m-t)//m if t else s
            assert val%p**j==0 and val%p**(j+1)
    C=[1]+[0]*(m-1)
    for p,w,sgn in slots:
        c,r=divmod(p**s-1,m)
        assert not r
        B=[1]+[0]*(m-1)
        for j in range(m):B[sgn*j%m]+=c
        C=conv(C,B)
    assert all((x-C[(b+a*pairshift)%m])%a==0 for b,x in enumerate(Y))
    assert all((x-y)%a==0 for x,y in zip(Y,C))==(pairshift%m==0)

def main():
    pp=[p for p in fk.primes_upto(5000) if p>5 and p%4==3]
    many=total=split=profiles=twos=0
    for m in (3,5,7,9,11,13,15,17,19,21,23,25,27,31,35,49,77,91):
        for a in (3,5):
            if m%a==0:continue
            pset=[p for p in pp if (p-1)%m==0][:12]
            rows=[]
            for p in pset:
                w=next(t for t in range(2,p) if pow(t,m,p)==1 and
                       all(pow(t,m//d,p)!=1 for d in fac(m)))
                Y,e=jacobi(p,m,w,a)
                check(Y,p,a,[(p,w,1)],e)
                rows.append((p,w,Y,e))
                split+=e==0
                profiles+=m
                total+=1
            assert len(rows)>=3
            for p,w,Y,e in rows:
                for r,z,W,f in rows:
                    if r>=p:continue
                    # Conjugate the r factor. Also compare changed orientation.
                    for h in sorted({0,1,2,min(fac(m))%m}):
                        T=[0]*m
                        for b,x in enumerate(W):T[(b*h)%m]+=x
                        j=(e-f*h)%m
                        V=conv(Y,rev(T))
                        check(V,p*r,a,[(p,w,1),(r,z,-h)],j)
                        profiles+=2*m
                        many+=1
                        twos+=j==0
            print('m a rows split',m,a,len(rows),sum(e==0 for _,_,_,e in rows))
    print('rows split pairs equal valuations',total,split,many,twos,profiles)
    # Elementary constants in (2841), evaluated with enclosing integer bounds.
    from fractions import Fraction as F
    # sqrt(2) in (1.41421,1.41422), ln(2) > .693 by atanh series.
    assert 141421**2<2*10**10<141422**2
    assert 2*sum(F(1,(2*k+1)*3**(2*k+1)) for k in range(5))>F(693,1000)
    assert 4*(F(141422,100000)+F(100000,141421)-2)/F(693,1000)<F(701,1000)
    assert F(701,1000)*(1+F(1,2**19))**2<F(702,1000)
    assert F(36,100)-F(1415,1000)*F(702,1000)/3-F(9,1024)>F(15,1000)
    print('PASS')
if __name__=='__main__':
    main()
