"""Here: python3 -I -B code/spheretest.py | cmp - code/receipts/spheretest.txt"""
# Diagnostic only. Constants are proved in sphere.py using rational bounds.
import sys
from pathlib import Path
from math import comb,prod
import mpmath as mp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primitive import hits,fac
mp.mp.dps=78

def test(n):
    m=n//2;b=n.bit_length();T=11*b
    lam=mp.mpf(104)*b/15;h=mp.mpf(1)/(5*b);R=mp.mpf(2)/3
    phi=prod((p-1)*p**(e-1) for p,e in fac(m).items())
    def irwin(t):
        return sum((-1)**i*comb(4,i)*max(t-2*h*(i-2),0)**3
                   for i in range(5))/(6*(2*h)**4)
    g=lambda t:mp.besseli(0,lam*mp.sqrt(1-(t/R)**2))/(2*R)
    c0=2*mp.quad(lambda t:irwin(t)*g(t),[0,2*h,4*h])
    def sinhc(z):
        return mp.sinh(z)/z if z else mp.mpf(1)
    def om(s):
        return sinhc(mp.sqrt(lam**2+(R*s)**2))*sinhc(h*s)**4/c0
    assert c0>mp.sinh(lam)/lam/mp.mpf('1.38')
    # Independent positive real integral for the sphere transform
    assert abs(2*mp.quad(lambda t:g(t)*mp.cosh(t),[0,R])*sinhc(h)**4/c0-om(1))<mp.mpf('1e-55')
    q=[mp.mpf(1)]
    roots=hits(n)|{n+m}
    for x in sorted(roots):
        a=-1/mp.log(mp.mpf(x)/n)
        for _ in range(2):
            q=[w+z*a for w,z in zip(q+[0],[0]+q)]
    def D(s):
        rr=list(mp.diffs(om,s,len(q)+1))
        return [mp.fdot(q,rr[j:j+len(q)]) for j in (1,2)]
    a=mp.mpf(n)/(n-1)
    r=D(1);l=D(-1)
    mu=[x+y/n**2 for x,y in zip(r,l)]
    assert mu[1]>mp.mpf(1)/b**9
    for target in (phi,2*m):
        c=-(mp.mpf(target)/n+a*mu[0])/mu[1]
        assert abs(c)+a<2*b**9
        def U(s):
            i,k=D(s)
            return a*i+c*k
        def V(s):return -s*U(s)+(s-1)*U(s-1)/n
        pole_error=abs((n*V(1)+V(0))/target-1)
        assert pole_error<mp.mpf('1e-53')
        gamma=abs(sum(V(-j)/mp.mpf(n)**j for j in range(5)))
        assert gamma<mp.mpf('1e-43')
        ratios=[]
        for r in [1,2,4]:
            t=mp.mpf('0.5')+mp.j*r*T
            up=mp.mpf(2)**(28-9*b)*T*b**10*n**3/r**3
            ratios.append(abs(V(t))/up)
        assert max(ratios)<1
        print(n,b,len(roots),target,int(mp.floor(mp.log10(abs(c)))),
              *[int(mp.ceil(mp.log10(x))) for x in (gamma,*ratios)])
print('N b degree P calibration floor(log10 |c|), ceil(log10 gamma5 V(T)/bound V(2T)/bound V(4T)/bound)')
for n in (2**41+3,11688203696403,2*3710369067405+1):
    test(n)
print('diagnostic PASS')
