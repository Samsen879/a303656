"""Here: python3 -I -B -S code/splitvariance.py check | cmp - code/receipts/splitvariance.txt"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,prod,ceil,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,phi,divisors,logbounds
from firstcap import up,geom,R
from ordscale import floorroot
from moments import expbounds
Z=59049

def verify():
    small=F(4,3)**(7*3)/105
    primes=fk.primes_upto(1<<14)[1:]
    assert primes[10]==37 and len(primes)==1899
    large=small*prod(F(128,p) for p in primes if 31<p<128)/128
    assert F(4,3)**7<11 and 3**7>max(small,large)>0
    assert 15*up(6,7)<28 and F(63,2)*up(4,3)<80
    assert F(21,2)*up(4,3)<27 and 16*up(1,6)<18
    # Products are rounded upward after each factor.
    a=1<<120;d=a
    for p in primes:
        n=floorroot(p**10<<840,7)
        assert n**7<=p**10<<840<(n+1)**7
        x=(p-1)*(n-d)
        a+=ceil(F(a*2*p*d,x))
    tail=F('2.01')*F(7,3)/64
    assert F(a,d)<F('4.066') and tail==F('.07328125') and F(a,d)/(1-tail)<F('4.6')
    assert F(2*16385,16384)*F(16385,16384)<F('2.01')
    assert logbounds(4096)[1]<9
    assert F('1.296')*(F(7,16)+F(10,4096))+F('2.43')*up(-96,7)<F('.58')
    assert F('1.296')*F(15,8)==F('2.43')
    assert 27*up(-61*5,28)<F('.015')
    assert F('.8')*up(4,21)*(F('.58')*F('4.6')+F('2.43')*F('.015'))<F('2.5')
    assert F(5,4)*up(3,4)*F(25,11)*9<44
    assert F(7,8)*F(5,2)**4<35 and F(5,4)*F(7,4)*F(5,2)**2<14
    assert F(9,5)**2*F(7,5)<F(8,3)**2
    print('kappa I seventh powers x1e6 up',ceil(small*10**6),ceil(large*10**6),'Euler x1e9 up',ceil(F(a,d)*10**9))
    g=lambda a,b:geom(256,a,b)
    h=lambda a,b:up(-256*a,b)/(1-F(257,256)*up(-a,b))
    costs=[F(280,3*256)*g(1,21),F(4928,3)*g(11,70),112*g(1,12),1520*g(4,21),80*(16+F(4,3))*h(25,168)]
    k=floorroot((255**5)<<360,3)
    assert k**3<=255**5<<360<(k+1)**3
    two=[240*256*h(1,6),F(18<<120,k),1269*256*h(1,3),54*up(-8*17,6)*g(1,12)]
    for no,vals,bound in [(1925,costs,'.00316'),(1926,two,'.001756')]:
        assert sum(vals)<F(bound)
        print(no,'x1e15 up',*(ceil(i*10**15) for i in vals+[sum(vals)]))
    j=256;V=F(7,10)*j
    assert F('.5322')<F(4,5)*F('.69') and up(-256,10)*60*V<1
    e=expbounds(F(16),120)[1]
    p=F(5,4)*(1+V/2)**3*up(-j,4)/(1-F(257,256)**3*up(-1,4))
    t=e*(1+V/32)**16*j**4*up(-j,2)/(1-F(257,256)**20*up(-1,2))
    assert 0<p<F(35,10**14) and 0<t<F(7,10**9)
    print('model failure x1e18 up',ceil(p*10**18),ceil(t*10**18),'PASS')

def load(a,b):
    t={}
    for line in (R/f'splitvariance_{a}_{b}.txt').read_text().splitlines():
        j,i,*row=map(int,line.split())
        assert (j,i) not in t and len(row)==21
        t[j,i]=row
    return t

def ratio(j,hi,whi):
    return F(hi,1<<18)*up(-5*j,4),F(whi*j**4,Z**2)*up(-3*j,2)

def samples(a,b):
    t=load(a,b)
    m={}
    for line in (R/'ordmoment.txt').read_text().splitlines():
        if line.split()[0].isdigit():
            j,n,*_=map(int,line.split())
            m[j]=n
    for line in (R/f'rowsold_{a}_{b}.rows').read_text().splitlines():
        j,n,terms,*_=map(int,line.split())
        r0,r1,r2=(t[j,i] for i in range(3))
        for i in (2,3,4,5,6,7,8,13,14,15,16):assert r0[i]==r1[i]+r2[i]
        assert r0[9]==max(r1[9],r2[9]) and r0[17]==max(r1[17],r2[17])
        for i,r in enumerate((r0,r1,r2)):
            allp,rare,c,rows,z,d,s,h,l,w,u,v,y,wz,sw,lo,hi,wt,x0,y0,n0=r
            assert (allp,rare)==(m[j],n) and r0[2]==terms
            assert c>=rows>=max(z,wz) and s>=d>=c and 0<=l-h<=2*(c+rows)
            assert 0<w<=l<=s<<18 and 0<wt<=hi<=sw and 0<=lo<=hi
            for f,g,nmax in ((u,v,y),(x0,y0,n0)):
                assert f*g*2>0 and 2*(f*g)**3>1<<j and nmax>0
                assert (not i) or (1 if lcm(f,g)<=1<<(2*j//5) else 2)==i
        a1,b1=ratio(j,r0[8],r0[16])
        print(j,terms,r0[3],r0[4],r0[13],ceil(a1*10**9),ceil(b1*10**9),ceil(F(r0[9]*10**6,r0[8])),ceil(F(r0[17]*10**6,r0[16])))
    return sum(t[j,0][0] for j in m if (j,0) in t)

def tfac(n):
    return prod(F(4,3) if s<=31 else F(2) for s in fac(n))

def first():
    j=23;X=1<<j
    table=load(0,32)
    primes=fk.inert_primes(10**7+1,2*X)
    data=Counter();weights=Counter()
    rare=miss=0
    for l,p in enumerate(primes):
        if not l%4096:fk.periods.cache_clear()
        M=p//2;h,g=fk.periods(p);A,B=M//h,M//g
        if 2*(A*B)**3<=p:continue
        rare+=1
        miss+=max(fac(M))>max(fac(lcm(h,g)))
        for u in divisors(A):
            for v in divisors(B):
                if 2*(u*v)**3<=p:continue
                assert pow(9,M//u,p)==pow(25,M//v,p)==1
                data[u,v]+=1
                weights[u,v]+=tfac(M//gcd(u,v))
    for i in range(3):
        n=terms=diag=square=pos=wpos=raw=wr=0
        top=(0,);wtop=(0,);wtotal=0;D=1<<64
        for (u,v),a in sorted(data.items()):
            c=gcd(u,v);m=lcm(u,v);P=u*v
            low=m<=1<<(2*j//5)
            if i and (i==1)!=low:continue
            n+=1;terms+=a;diag+=P*a;square+=P*a*a
            b=F(4*X,5*j*P*phi(m)) if low else F(5*X,4*m*P)
            bw=F(j*X,2*m*P)*tfac(m//c)
            t=weights[u,v]
            val=P*max(0,a-b)**2;wv=P*max(0,t-bw)**2
            raw+=int(val*D);wr+=int(wv*D);wtotal+=P*t*t
            pos+=val>0;wpos+=wv>0
            top=max(top,(val,u,v,a));wtop=max(wtop,(wv,u,v,a))
        r=table[j,i]
        assert r[:7]==[len(primes),rare,terms,n,pos,diag,square]
        assert r[13]==wpos and r[14]==wtotal*Z**2
        assert F(r[7],1<<18)<=F(raw,D)<=F(raw+n,D)<=F(r[8],1<<18)
        assert F(r[15],Z**2)<=F(wr,D)<=F(wr+n,D)<=F(r[16],Z**2)
        assert list(top[1:])==r[10:13] and list(wtop[1:])==r[18:21]
        assert top[0]*(1<<18)<=r[9] and wtop[0]*Z**2<=r[17]
    print('fibrekit',len(primes),rare,len(data),sum(data.values()),'larger factor',miss,'PASS')

def extremes():
    for a,b in [(0,32),(32,256)]:
        t=load(a,b)
        for j in sorted({j for j,i in t}):
            r=t[j,0]
            # Upper i and lower ii via the outer endpoints.
            assert r[8]**4<1<<(72+5*j)
            assert (r[15]*j**4)**2>2700**2*Z**4*(1<<(3*j))
            if j<36:continue
            assert r[10:13]==r[18:21]
            u,v,n=r[10:13];m=lcm(u,v)
            assert n==1
            hi=1<<j
            found=[]
            for c in range(((hi>>1)+m-1)//m,(hi-1)//m+1):
                if c%2==0:continue
                p=2*c*m+1
                if p>=2*(u*v)**3:continue
                if pow(9,c*m//u,p)==pow(25,c*m//v,p)==1 and fac(p)=={p:1}:found.append(p)
            p,=found
            h,g=fk.periods(p)
            assert (p//2//h)%u==(p//2//g)%v==0
            assert (p//2//h)*(p//2//g)>=u*v
            y=t[j,2]
            print('extreme',j,u,v,p,h,g,'large share ppm lower',y[7]*10**6//r[8],y[15]*10**6//r[16])
    print('sixteen ratios i<1 ii>2700 PASS')

if __name__=='__main__':
    mode,=sys.argv[1:]
    if mode=='extremes':extremes()
    elif mode=='constants':verify()
    elif mode=='first':first()
    else:
        assert mode in ('check','short')
        verify()
        print('j visits rows over over_I ratio x1e9 up, weighted x1e9 up, largest row shares x1e6')
        a=samples(0,32)
        if mode=='check':
            a+=samples(32,256)
            assert a==10575634156
        print('positions',a,'PASS')
