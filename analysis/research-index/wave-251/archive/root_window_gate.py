"""Independent exact whole-window gate; standard library, no producer imports.
Analytic lemmas and finite moment/geometry certificates are separate inputs.
The program never constructs the doubly exponential X or the modulus q.
"""
from fractions import Fraction as Q
from math import isqrt
import json
from pathlib import Path
SCALE=10**18
BASE=224201585006408
TARGET=224202369437801
def ceiling(x): return (x.numerator+x.denominator-1)//x.denominator
def rsqrt(x,grid=10**6):
    n=ceiling(x*grid*grid)
    r=isqrt(n)
    if r*r<n:r+=1
    return Q(r,grid)
def log_bounds(x,n=64):
    assert x>=1
    y=(x-1)/(x+1)
    value=sum((2*y**(2*j+1)/Q(2*j+1) for j in range(n)),Q(0))
    return value,value+2*y**(2*n+1)/((2*n+1)*(1-y*y))
l2,h2=log_bounds(Q(2));l21,h21=log_bounds(Q(21,16))
assert Q(693147,10**6)<l2<h2<Q(693148,10**6)
assert Q(3044522,10**6)<l21+4*l2<h21+4*h2<Q(3044523,10**6)
l10,h10=log_bounds(Q(5,4))
assert Q(13815510,10**6)<6*(l10+3*l2)<6*(h10+3*h2)<Q(13815511,10**6)
c,d,e=(Q(n,10**24) for n in (271772074279126736580,759407019371064967,291803558458345998))
A=1/(1-e);alpha=A-1;beta=(c-d)/(1-e);k0=Q(8,225)
# Two independently checked physical moment gates: K10<2869/600,
# K22<7/20, K32<31/100. K32 has kappa exponent 2, not 3.
K=Q(2869,600)

def evaluate(s,w,inert):
    z=21*2**(s-6);C=Q(693147,10**6)*2**s
    low=Q(3044522+(s-6)*693147,10**6)
    high=Q(3044523+(s-6)*693148,10**6)
    assert z>=3**31 and low>=32 and C>=2*z and C>=140
    assert Q(104,69)*z+230<2**(s-1)
    assert 2**(s-5)>10*2**33+320
    assert 1000*(1+Q(1,2**230))<1024
    z34=isqrt(isqrt(z**3));z78=isqrt(isqrt(isqrt(z**7)))
    tail=Q(12,z34)+Q(168,z78)+(6019+10*high+37/low)/z
    Rt=Q(101,100)*(24*tail+Q(3936,25*z))*Q(2500,24649)
    Rf=(20000*(1+Q(25*s,18))+512)/C
    divisor=Q(891,500)*(high+1/(2*low))
    phi=Q(50,9)/C*(Q(3,2)*(divisor-low)+Q(8,5))+Q(325,108)*z/C**2+Q(775,72)*divisor/C**2
    assert 0<phi<Q(1,16)
    G=rsqrt(Q(301,500)*high);t=k0*w/G
    delta=K*Q(4*10**10,12**12)*(w-beta)**12/(A**11*w*w)
    assert Q(BASE,SCALE)+delta<Q(225,10**6)
    testnorm=G*G/(k0*k0*A**3)*(alpha*Q(7,20)+beta*Q(31,100))+delta/t**2
    phim=phi
    WH=None;WL=None
    if inert:
        WH=rsqrt(Q(761,100)*high,10**12)
        assert low>=Q(103,2)
        # Independently enumerated short mass >8.46, followed by a
        # disjoint unique-large-prime extension proved by BMOR Cor.1.7.
        # For log Z>=51.5 this gives total short mass >12.6.
        WL=Q(63,5)
        assert 0<WL<WH
        phim=Q(50,9)*(WH-WL)/C+Q(325,108)*z/C**2+Q(80,27)*WH/C**2
        assert 0<phim<phi
    eps=Q(1,2**220);f=1+Q(1,SCALE)
    payments={'head':delta,'tail':f*Rt/t**2,'finite_rectangle':f*Rf/t**2,
        'full_prefix_square':f*phi/t**2,'signed_mixed':2*f*rsqrt(phim*testnorm,2**300),
        'endpoints':f*(3*eps/t**2+6*eps/t)}
    ticks=ceiling(SCALE*sum(payments.values()))
    result={'s':s,'Z':str(z),'w':str(w),'t':str(t),'Csp_upper':str(G),
       'inert_only':inert,'payment_ticks':ticks,'cap_ticks':BASE+ticks+2,
       'component_ceilings':{name:ceiling(SCALE*v) for name,v in payments.items()},
       'Phi_full':str(phi),'Phi_signed':str(phim),'test_square_norm':str(testnorm),
       'W_upper':str(WH),'W_low_lower':str(WL)}
    assert result['cap_ticks']<TARGET
    return result

if __name__=='__main__':
    outcomes=[evaluate(77,Q(143,1000),False),evaluate(76,Q(149,1000),True)]
    Path(__file__).with_suffix('.json').write_text(json.dumps(outcomes,indent=2)+'\n')
    for out in outcomes:
        print('s',out['s'],'payment',out['payment_ticks'],'strict cap ppm',Q(out['cap_ticks'],10**12))
        print(out['component_ceilings'])
    print('PASS: exact rational gates, genuine all-real whole-window conclusion')
