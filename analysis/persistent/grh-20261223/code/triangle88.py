"""Here: python3 -I -B -S code/triangle88.py | cmp - code/receipts/triangle88.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds,expbounds
D=10**12
U=10**19
N=1<<15
k=440
n=88
T=list(map(int,Path(__file__).with_suffix('.dat').read_text().split()))
assert len(T)==k+1

def rk(i):
    a,b=0,U+1
    while b-a>1:
        v=(a+b)//2
        if v**(2*n)<<i <= U**(2*n):a=v
        else:b=v
    assert a**(2*n)<<i<=U**(2*n)<(a+1)**(2*n)<<i
    return a

def circle():
    # Both signs of cos(phi), t=tan(phi/2) between 0 and 1.
    R=[rk(i)for i in range(n+1)]
    assert sum(abs(a) for a in T)<46*D
    assert F(2*k*92,U)+F(n+1,U)*(2*n+1)<F(1,10**10)
    margin=F(4,10000)
    a=2*sum(abs(v)*i*i for i,v in enumerate(T))
    b=D*sum(i*i for i in range(n+1))
    assert F(a+b,2*D*N*N)<margin-2*F(1,10**10)
    # All trigonometric function values are computed by directed
    # integer arithmetic on an exactly parametrized rational circle.
    gap=U*D*margin.numerator//margin.denominator
    assert F(gap,U*D)==margin and U%D==0
    print('derivative sum ceil',ceil(F(a+b,D)),'r88',R[-1],flush=True)
    for j in range(N+1):
        q=N*N+j*j
        y=2*j*N
        for x in (N*N-j*j,j*j-N*N):
            assert x*x+y*y==q*q
            c,s=U,0
            v=T[0]*U
            real=U**2;imag=0
            for i in range(1,k+1):
                c,s=(x*c-y*s)//q,(x*s+y*c)//q
                v+=2*c*T[i]
                if i<=n:
                    real+=R[i]*c
                    imag+=R[i]*s
            assert v>=gap and ((v-gap)*(U//D))**2>=real**2+imag**2,(x,y,q)
    print('circle',2*(N+1),'certified margin',margin,'PASS',flush=True)

def analytic():
    h,H=[a/n for a in logbounds(2)]
    t=[F(v,D) for v in T]+[F(0)]
    a=F('1.00001')
    # cosh(h/2) < a, sinh(x)/x <= cosh(x).
    assert (expbounds(H/2,10)[1]+expbounds(-h/2,10)[1])/2<a
    assert max(abs(x) for x in t)==t[0]
    W=F('2.4652')
    assert F('2.4651')<t[0] and t[0]*a<W
    assert t[0]*(a-1)<F('.00005')
    assert 0<t[1]<t[0] and t[0]*a-t[1]<F('.726')
    def u(x):return F(ceil(x*U),U)
    g=sum((W-min(t[i:i+2])+F('.00005'))*u(logbounds(F(i+1,i),12)[1])for i in range(1,k+1))
    y=u(expbounds(-h*(k+1)/2,24)[1])
    tail=2*W*y/(1-y*y)
    assert g<F('11.06') and tail<F('.896')
    assert logbounds(F('6.28'))[0]+F('.577')+2*n*h>F('3.79')
    pole=sum((1 if i==0 else 2)*abs(t[i])*a*H*u(expbounds((i+1)*H/2,24)[1])for i in range(k+1))
    assert pole<F('.81')
    # Include all integer norms and account for exact grid points at powers of two.
    assert 32**n<=2**(k+1)<33**n
    prime=0
    for m in range(2,33):
        i=(m**n).bit_length()-1
        assert i<=k
        prime+=F(3,2)*max(0,-min(t[i:i+2])+F('.00005'))
    assert prime<F('.77') and expbounds(F(1),12)[0]>F(8,3)
    E=F('.726')+F('11.06')+F('.896')-F('3.79')*F('2.4651')+F('.81')+F('.77')
    assert E<W*logbounds(F('7.5'))[0]
    print('bounds x1e9 ceil F0 gamma_grid tail pole prime total',
          *[ceil(v*10**9)for v in [t[0]*a,g,tail,pole,prime,E]])
    # Prove both weights without scaling.
    b=expbounds(H,14)[1]
    assert b<F('1.008') and 2*b<F('2.016')
    assert 2*b*b<4
    main=(2*b-1)*(1-1/b)/(2*h)
    inv=(n+1)*H/2
    sq=F('1.414214')
    assert sq*sq>2 and main<F('.505913') and inv<F('.350512')
    theta=F(1)
    assert theta*main<F('.506') and theta*inv<F('.35056')
    assert W<F('2.47') and W*sq<F('3.487')
    assert 2*inv<1 and main<1
    print('main and zero coefficients, x1e9 ceil',*[ceil(y*10**9)for y in (main,inv,sq*W,W)])
    print('theta',theta,'PASS')
if __name__=='__main__':
    analytic()
    circle()
