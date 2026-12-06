from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell = (f[k] for k in ("E","S","BASE","pell"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert E>0 and S>0 and BASE[0]**2>10**15

def Q(k,x):
    return 17600*x*x - 2*k*(x*x+178*x+1) - k*k

def components(p,r,point):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert (r*r-250)%p == 0
    assert pell(2*S,p) == (1,0) and pell(2*E,p) == point
    a,b = point
    return (a+r*b)%p,(a-r*b)%p

spec = [
    (53,12,(19,33),(0,19,46,50)),
    (79,31,(9,51),(0,3,14,16,20,37,42,63,72,74)),
    (83,1,(56,75),(0,15,20,26,38,46,49,55,70,79,82)),
    (107,6,(59,32),(0,20,25,28,35,43,69,74,76,81,87,91,98,99,101)),
]
tables = {}
for p,r,point,want in spec:
    x,y = components(p,r,point)
    table = {}
    for k in range(p):
        v = tuple(z%p for z in (50000-(k+180)**2,Q(k,x),Q(k,y)))
        if all(z==0 or pow(z,(p-1)//2,p)==1 for z in v):
            table[k] = v
    assert tuple(table) == want
    tables[p] = table
assert all(isqrt(n)**2!=n for n in (17600,18316))

def read(k,p):
    if k.denominator%p==0:
        return (1,1,1) if p%4==1 else None
    return tables[p].get(k.numerator*pow(k.denominator,-1,p)%p)

B = 26129
cap = 250*B
passed = [set() for _ in range(3)]
for b in range(1,isqrt(cap)+1):
    # The exact arc is contained in (-2/3,-3/5) union (0,1/10).
    arcs = (range((-2*b)//3-1,(-3*b)//5+2),range(0,b//10+1))
    for arc in arcs:
        for a in arc:
            q = a*a+b*b
            N = 20*(b*b-10*a*b-19*a*a)
            if q>cap or not -2*q<N<0 or gcd(a,b)!=1:
                continue
            k = F(N,q)
            if k.denominator>B:
                continue
            for i,p in enumerate(tables):
                if read(k,p) is None:
                    break
                if i:
                    passed[i-1].add(k)

witnesses = (F(-172,181),F(-4540,4181),F(-44240,26129))
for i,(values,k) in enumerate(zip(passed,witnesses),2):
    d = min(v.denominator for v in values)
    assert {v for v in values if v.denominator==d} == {k}
    assert all(all(read(k,p)) for p in tuple(tables)[:i])
k = witnesses[-1]
assert passed[-1] == {k} and k.denominator%53 == 0

a,b = -603,971
q = a*a+b*b
assert F(20*(b*b-10*a*b-19*a*a),q) == k
y0 = F(100*(b*b+4*a*b-a*a),q)
assert y0 == F(-3525640,26129) and (180+k)**2+y0*y0 == 50000

x,y = components(151,34,(137,51))
j = k.numerator*pow(k.denominator,-1,151)%151
assert tuple(Q(j,z)%151 for z in (x,y)) == (89,112)
assert all(pow(z,75,151)==150 for z in (89,112))
print("sharp denominator floors",181,4181,26129)
print("unique four-prime survivor at the cap fails both 151 components")