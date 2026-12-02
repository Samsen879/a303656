"""Independent signed-area, endpoint, and exact H91 chart checks."""
from ast import literal_eval, parse
from collections import defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def clean(v):
    return {q: F(c) for q,c in v.items() if c}


def add(target, v, scale=1):
    for q,c in v.items():
        target[q]+=scale*c


def radical(x):
    # sqrt(n/d)=sqrt(n*d)/d, then remove integer square factors.
    v=x.numerator*x.denominator
    r=1
    p=2
    while p*p<=v:
        while v%(p*p)==0:
            r*=p
            v//=p*p
        p=3 if p==2 else p+2
    return v,F(r,x.denominator)


def value(line,x):
    a,b=line
    return a+b*x


def primitive(line,x):
    a,b=line
    if a:
        q,c=radical(value(line,x)/x)
        return {q:-2*c/a}
    q,c=radical(1/b)
    return {q:-c/x}


def signed_area(caps,switch=False,full=False):
    one,diag,anti,twice=((F(1),F(0)),(F(0),F(1)),(F(1),F(-1)),(F(0),F(2)))
    lines={one,diag,anti,twice}|{line for cap in caps for line in cap}
    cuts={F(0),F(1)}
    for (a,b),(c,d) in combinations(lines,2):
        if d!=b:
            z=(a-c)/(d-b)
            if 0<z<1:
                cuts.add(z)
    marks=sorted(cuts)
    ans=defaultdict(F)
    for a,b in zip(marks,marks[1:]):
        mid=(a+b)/2
        what=lambda z:value(z,mid)
        bot=max((diag,anti),key=what)
        candidates=[]
        if full:
            candidates.append((bot,one))
        for cap in caps:
            candidates.append((bot,min((one,*cap),key=what)))
        if switch:
            candidates.append((max((bot,twice),key=what),one))
        merged=[]
        for low,high in sorted(candidates,key=lambda w:what(w[0])):
            if what(low)>=what(high):
                continue
            if merged and what(low)<=what(merged[-1][1]):
                merged[-1]=(merged[-1][0],max(merged[-1][1],high,key=what))
            else:
                merged.append((low,high))
        for lo,hi in merged:
            add(ans,primitive(lo,b));add(ans,primitive(hi,b),-1)
            if a:
                add(ans,primitive(lo,a),-1);add(ans,primitive(hi,a))
            else:
                assert lo[0]==hi[0]>0  # identical 1/sqrt(x) singularities cancel
    return clean(ans)


def area_and_exponents():
    rec=((F(1),F(-1,2)),(F(2),F(-3)))
    old=((F(1),F(-1,2)),(F(10,11),F(-17,22)))
    old_preprint=((F(12,17),F(-6,17)),)
    paired=((F(1),F(-1,2)),(F(17,19),F(-14,19)))
    preprint=tuple((F(c,b),F(-a,b)) for a,b,c in (
        (2,13,8),(64,325,207),(271,896,621),(1,1,F(3,2))))
    assert signed_area([],full=True)=={1:F(1)}
    jobs=[
        ('old published',[rec,old],False,{2:1,1:F(1,4),39:F(-1,5)}),
        ('switch',[],True,{2:F(1,2)}),
        ('old published and switch',[rec,old],True,{2:F(5,4),1:F(1,4),39:F(-1,5)}),
        ('old preprint and switch',[rec,old,old_preprint],True,{2:F(5,4),1:F(11,12),33:F(-1,3)}),
        ('paired published and switch',[rec,old,paired],True,{2:F(5,4),1:F(5,17),483:F(-1,17)}),
        ('paired preprint and switch',[rec,old,paired,preprint],True,
         {2:F(5,4),1:F(29,23),10:F(-3,4),182:F(7,828)}),
    ]
    for title,caps,sw,answer in jobs:
        got=signed_area(caps,sw)
        assert got==answer,(title,got,answer)
        with localcontext() as ctx:
            ctx.prec=48
            p=100*sum(Decimal(k).sqrt()*Decimal(c.numerator)/Decimal(c.denominator)
                      for k,c in got.items())
        print(title,f'{p:.6f}%')
    assert 14*F(513,1000)+19*F(516,1000)<17
    assert F(7,8)*F(513,1000)+F(516,1000)<F(31,32)
    assert 17*F(512,1000)+22*F(515,1000)>20 and 3*F(512,1000)+F(515,1000)>2
    a,b=F(530,1000),F(532,1000)
    assert all(a*x+b*y<z for x,y,z in ((2,13,8),(64,325,207),(271,896,621),(1,1,F(3,2))))
    assert F(64,286)*F(550,1000)+F(325,286)*F(552,1000)+F(79,286)>1
    # Derive the preprint's three powers from theta=7/64 and the packed common length.
    theta=F(7,64)
    terms=((F(1,12),F(1,3)),((1-2*theta)/(12-28*theta),(2-7*theta)/(6-14*theta)),
           (F(3,28),(2-7*theta)/(14-28*theta)),(F(1),F(-1,2)))
    assert [(F(1,2)-t,F(3,2)-s-t,t) for s,t in terms]==[
        (F(1,6),F(13,12),F(1,3)),(F(64,286),F(325,286),F(79,286)),
        (F(271,700),F(896,700),F(79,700)),(F(1),F(1),F(-1,2))]
    print('BC second block exponent 7 alpha/8 + beta bound below 31/32 on the claimed triangle')


def endpoint_check():
    W,a=695533608,644012603
    left,right=3**10+5**8,3**12+5**8
    cases=((23,47),(59,83),(13805303,21201145502473319659))
    count=0
    for (u,v),(s,t) in product(cases,((left,right),(right,left))):
        if gcd(u*v,W)>1 or gcd(u,v)>1:
            continue
        j=(a-s)*pow(u,-1,W)%W
        l=(s-t+u*j)*pow(v,-1,W*u)%(W*u)
        n=t+v*l
        step=W*u*v
        assert (n%W,(n-s)%u,(n-t)%v)==(a,0,0)
        def x(T):
            return F(T-t,step)+F((t-s)*pow(v,-1,W*u),W*u)-F(j*pow(v,-1,W),W)
        for i,k in product((-2,0,1),(0,1,4)):
            for lshift,rshift in product((F(-1,2),F(0),F(2,3)),repeat=2):
                X=n+i*step+lshift
                T=n+(i+k)*step+rshift
                if T<X:
                    continue
                actual=sum(X<n+j*step<=T for j in range(-4,8))
                assert x(T).__floor__()-x(X).__floor__()==actual
                assert x(T)-x(X)==(T-X)/step
                count+=1
    assert count>=120
    print('Exact reciprocal endpoint floors, including hits, fractional endpoints and reflection:',count)


def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def chart_check():
    # F comes from 10000*T^4*(100Z^4+36Z^2+5) and Z^2=(T-T^-1)^2/1000.
    A=[1,0,-2,0,1]
    raw=[x+360*y+50000*(i==4)
         for i,(x,y) in enumerate(zip(mul(A,A),[0,0]+A+[0,0]))]
    assert raw==[1,0,356,0,49286,0,356,0,1]
    for u in (-50,-1,0,1,13,97):
        # Check the line intersection parametrization as rational arithmetic.
        t=24+F(34176-1308*u,u*u-712)
        y=654+u*(t-24)
        z2=(t-1/t)**2/1000
        assert y*y==712*t*t+17604
        assert 100*z2*z2+36*z2+5==((t**4-178*t*t-1)/(100*t*t))**2+(y/100)**2
    P=(-1,0,-178,0,1)
    den=[-712,0,1]
    num=[24*den[0]+34176,-1308,24]
    yn=[654*den[0],34176,654-1308]
    assert all(a==712*b+17604*c for a,b,c in zip(mul(yn,yn),mul(num,num),mul(den,den)))
    assert [a-b for a,b in zip(raw,mul(P,P))]==[0,0,0,0,17604,0,712,0,0]
    assert (-F(17604,712))**2!=1
    def frozen_words(data,names):
        cert={}
        for node in parse(data).body:
            if node.__class__.__name__=='Assign' and node.targets[0].__class__.__name__=='Name':
                name=node.targets[0].id
                if name in names:
                    cert[name]=literal_eval(node.value)
        return cert
    current=(ROOT/'sources/2187/verify_h91.py').read_text()
    old=(ROOT/'dependencies/h91_crossphase.py').read_bytes()
    assert sha256(old).hexdigest()=='5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70'
    cert=frozen_words(current,('E','S','GAMMA'))
    original=frozen_words(old.decode(),('E','S','BASE'))
    assert (cert['E'],cert['S'],cert['GAMMA'])==(original['E'],original['S'],original['BASE'])
    E,S=cert['E'],cert['S']
    x,z=cert['GAMMA']
    assert x*x-250*z*z==1 and E%128==S%128==64
    def pair(a,b,m):
        x,z=a;y,w=b
        return (x*y+10*z*w)%m,(x*w+y*z)%m
    def power(e,m):
        n=(1,0);v=(x,5*z)
        for bit in bin(e)[2:][::-1]:
            if bit=='1':
                n=pair(n,v,m)
            v=pair(v,v,m)
        return n
    q=(power(E,8),power(S,8))
    assert q==((1,0),(1,0))
    assert all(pair((a,b),(a,b),8)!=(3,0) for a,b in product(range(8),repeat=2))
    print('Exact H91 norm polynomial and rational chart, frozen orbit modulo 8:',q)


if __name__=='__main__':
    area_and_exponents()
    endpoint_check()
    chart_check()
