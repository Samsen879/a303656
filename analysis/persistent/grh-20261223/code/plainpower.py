"""Here: python3 -I -B -S code/plainpower.py | cmp - code/receipts/plainpower.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,factorial
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from chargedcheck import euler7
r=Path(__file__).parent/'receipts'
Z=10**8
mu=F(6,7)
s0=F(1,28)
d=F(1,100)
raw={226:629674,236:291138,246:134657,256:62309}
def log2():
    x=F(1,3)
    v=2*sum(x**(2*i+1)/(2*i+1) for i in range(36))
    z=F('.693147180559945310')
    assert F('.693147180559945309')<v<v+3*x**73<z
    return z
c=log2()
@cache
def up2(x):
    k=x//1;t=(x-k)*c
    a=sum(t**i/factorial(i) for i in range(27))+2*t**27/factorial(27)
    return F(2)**k * F(ceil(a*10**25),10**25)
@cache
def power(x,a,b):
    x=F(x)
    u=x.numerator**a*10**(30*b);v=x.denominator**a
    m=(u//v).bit_length()//b+1
    z=0
    for i in reversed(range(m)):
        g=z+(1<<i)
        if g**b*v<=u:z=g
    assert z**b*v<=u<(z+1)**b*v
    return F(z+1,10**30)
def L(J,x,y=0):
    assert x>y>=0
    return up2(-x*J)/(1-up2(y-x))
def costs(J,s,h,gc,gp,shift=F(121,8)):
    # C^s, P^(3/5), H=X^h, G_C, G_P. Units before the 1e-8 rounding.
    v=F('.693')*J
    assert J>=226 and v>=156 and F(1,6)<=h<=F('.175')
    assert J//3+2 < F(J-1,2)-7
    x=F(3,4);y=F(51,28);z=mu*s-1+s0
    assert F('.648')/x+F('.00002')<F('.8641')
    assert F(1,2)/y+F(1,2**37)<F('.275')
    assert 7*z>3 and F(1,14)/z+F(1,2**37)<F(1,14)/z+F('.00001')
    assert (F(1)+F(1,2**223))*(F('.35056')+F(1,2**225))<F('.351')
    assert (F(1)+F(1,2**223))*F('2.221')*(3*h+F('6.9')/v)<F('1.27')
    t1=465*power(F('.351')/v,6,7)*F('.8641')*up2(x*shift)*L(J,x/6-s0)
    t2=465*power(F('1.27'),6,7)*F('.275')*L(J,F(11,28)-y*h)
    t3=(465*power(F(1,14)/z+F('.00001'),1,7)*power(gc,6,7)
        *L(J,z*h-s0,mu*d))
    t4=5*294*45*gp*up2(F(11,75))*L(J,F(11,75),d)
    return t1,t2,t3,t4
def entries(J):
    t=(r/'matchcap_check.txt').read_text().splitlines()
    row,=[l for l in t if l.startswith('best %d 3072 '%J)]
    return [int(v)+raw[J] for v in row.split()[3::2]]
params=[(F('1.9'),F('.172'),F(1),F(1)),(F('1.8'),F('.174'),F(1,8),F(1,8)),
        (F(2),F(1,6),F(8),F(8)),(F('1.9'),F('.168'),F(1,8),F(8))]
def tests():
    # Independent checks of the small inequalities, including (1286).
    from shortcheck import budget
    from complement import ehi,loghi
    euler7()
    assert loghi(960)<F('6.9') and ehi(F('31.66')/7)<F('92.1')
    assert all(budget(J)==raw[J] for J in raw)
    assert F(4,3)**10<=18
    assert (F('92.1')**7+36**7)<93**7
    assert F('2.08')<44 and 44**3>80000 and 258+36==294
    assert F(1,3)-F(1,15)-F(3,25)==F(11,75)
    assert F(1,15)<F(3,25)
    assert F(121,8)<F(226,6)-20
    assert F(226,6)>37
    assert F(19,10)*mu-1+s0==F(93,140)
    for J in raw:
        a=entries(J)
        print('J',J,'raw',*a)
        for i,p in enumerate(params):
            v=costs(J,*p)
            e=ceil(sum(v)*Z)
            print('method',i,'four charges x1e12',*(ceil(q*10**12) for q in v),
                  'total x1e8',e,'left',*(n-e for n in a))
if __name__=='__main__':tests()
