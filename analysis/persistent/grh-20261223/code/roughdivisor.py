"""Here: python3 -I -B -S code/roughdivisor.py | cmp - code/receipts/roughdivisor.txt"""
from fractions import Fraction as F
from itertools import product
from math import ceil, factorial, gcd, isqrt, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,logbounds

def weights(b):
    c=b.bit_length()-1
    return F(16,3*b*(b-1))+F(1,b*c*(c+1))

def kernels():
    L=510
    assert F(9,50)*4096*logbounds(2)[0]>L
    assert F('1.36')*(F(1,L)+F(1,2))<F('.72')
    width=F(23,12)
    assert 6/width/2==F(36,23)
    assert logbounds(15)[1]+3+4/(width*L)+F('.96')*F(36,23)<F('7.3')
    pref=F('2.001')*(3+F('7.3')/L)
    assert 2*(1+F(1,2**4096))<F('2.001')
    u=F(50,9)
    assert 2*u*(1-u/6)==F(200,243)<F(5,3)
    assert pref/F(200,243)<F('7.34')
    assert pref/(4*F(22,23))<F('1.58')
    print('kernel upper x1e9',ceil(pref/F(200,243)*10**9),
          ceil(pref/(4*F(22,23))*10**9))
    assert F(16,3*8)+F(1,3)==1
    assert F(1,2**512*512)+logbounds(2)[1]/2<F('.347')
    # A monotone algebraic majorant for each log-scale interval.
    z=128*F('.693')
    assert logbounds(2)[0]>F('.693')
    assert F('.45')*(6+4/z)/(2**32*z)<F(1,10**9)
    grid=10**12
    mass={i:ceil(logbounds(F(i+1,i))[1]*grid)+1000 for i in range(4,32)}
    total=F(0)
    for k in range(1,4):
        cells=[t for t in product(mass,repeat=k)
               if 16-k<sum(t)<32 and sum(t)-min(t)<3*(min(t)+1)]
        v=F(sum(prod(mass[i]for i in t)for t in cells),grid**k*factorial(k))
        total+=v
        print('k cells bound x1e9',k,len(cells),ceil(v*10**9))
    rep=(2+2*512*F('.694'))/(2**128-1)
    assert logbounds(2)[1]<F('.694') and total+rep<F('1.75')
    debit=F('1.58')*F('1.75')+F('7.34')*F('.347')/16
    assert debit<F('2.925')
    print('repeated cases x1e30',ceil(rep*10**30),'total x1e9',ceil((total+rep)*10**9),
          'charge x1e9',ceil(debit*10**9))
    assert 5*F('2.925')/180000==F('.00008125')

def price(key):
    data=Path('code/receipts/mixcheck'+key+'.txt').read_text().splitlines()
    assert len(data)==18 and data[-1]=='PASS'
    a=[l.split() for l in data[1:-1] if ' m 0 ' in l]
    assert len(a)==4 and min(int(r[-1])for r in a)>0
    return F(min(int(r[7])for r in a),10**12)

def thresholds():
    old=price('12_cut')
    inc=price('13_cut')-old
    assert inc==F('.000082093455')
    extra=inc-F('.00008125')
    t=F('.101281020186')+extra
    u=F('.101269488386')+extra
    v=F(5,4096*255)
    assert t==F('.101281863641')<F('.101285807258')-v+extra
    assert u==F('.101270331841')<old+F('.000065835227')*15/16-v-F('.000037002502')-F('.000018382353')+extra
    print('gain x1e12',int(extra*10**12),'thresholds',int(t*10**12),int(u*10**12))
    # j*16*B*sqrt(N/pi) <= (16/3)*425*j^3/256.
    y=F(16,3)*425*4096**3/256
    assert y**100<2**4096 and 3*100<4096*F('.693')
    for j in [4096,8192,16384,65536,2**20,2**32,2**64,2**128,2**256,2**1024]:
        b=((j+1)//4).bit_length()-1
        w=weights(b)
        assert w>=F(1,b*b) and w<=weights(b-1)
        loss=isqrt(int(180000/w))+1
        assert loss*loss*w>180000
        assert 16*2**b*loss*j<=F(16,3)*425*j**3/256
        print('log2 j, b, pi, ceiling loss',j.bit_length()-1,b,w,loss)

def examples():
    total=cover=light=heavy=proper=repeat=0
    for p in fk.primes_upto(10**6):
        if p<7 or p%4!=3:continue
        h,g=fk.periods(p)
        M=(p-1)//2
        C=M//lcm(h,g)
        assert C==gcd(M//h,M//g)
        total+=1
        if C**50<p**9:continue
        cover+=1
        d=next(t for t in divisors(C) if t**50>=p**9)
        assert pow(9,M//d,p)==pow(25,M//d,p)==1
        proper+=int(d!=C)
        q=min(fac(d))
        assert (d//q)**50<p**9
        if d**25>=p**6:
            assert q**4>d and sum(fac(d).values())<=3
            heavy+=1
            repeat+=int(max(fac(d).values())>1)
        else:light+=1
    assert proper*heavy*light*repeat>0
    print('inert, eligible, below, above, proper, repeated above',total,cover,light,heavy,proper,repeat)

if __name__=='__main__':
    kernels();thresholds();examples()
    print('PASS')
