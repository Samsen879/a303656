"""Here after bash code/ordcouple.sh 4 m test for m=1,2,3: python3 -I -B -S code/coupverify.py"""
import sys
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordverify import cost,run,fk
def special(mode,p):
    I=cost(p);z=F(1,p)
    if mode==1 or (mode==3 and p<=5):
        return F(1),1+(I-1)*z,(2*I-1)*(1-z),I*(1-z)
    a=1+2*I*z/(1-z)
    h=1-I*z/((1-z)*a)
    m=I*(1+z)*h*h/(1-z)
    return I/(h*a),a*h*h,m,m
def check(mode):
    ct=0
    for p in list(fk.primes_upto(251))[1:]:
        I=cost(p);z=F(1,p)
        f,v,m,c=special(mode,p)
        den=1+f*z/(1-z)
        def g(i):return den if i<=0 else f*z**i/(1-z)
        for b in range(13):
            for a in range(b+1):
                y=I*z**b*((b-a+1)/(1-z)+2*z/(1-z)**2)-(I-1 if b==0 else 0)
                w=v*g(a)*g(b)+m*z*g(a-1)*g(b-1)
                w+=sum(c*z**k*g(a-k)*g(b-k) for k in range(2,b))
                w+=c*z**max(b,2)*den**2/(1-z)
                assert y<=w
                if mode==1 or (mode==3 and p<=5):
                    assert w-y==((I-1)*z**(a+b-1) if a else 0)
                if b==0:assert w==y
                ct+=1
    print('survivals mode',mode,ct,'PASS')
    run(mode,special)
if __name__=='__main__':
    for m in range(1,4):check(m)
