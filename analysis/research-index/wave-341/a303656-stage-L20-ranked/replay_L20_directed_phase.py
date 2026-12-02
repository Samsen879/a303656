import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

eps = F(1, 2**50)
theta3 = 1-(F(1,2)-eps)/13-F(1,4)/533
theta5 = 1-(F(1,3)-eps)/13-F(11,24)/533
q = F(1,5)
nu = sum(e*e*q**e for e in range(12))/sum(q**e for e in range(12))
assert all(F(n, 2**56) < eps for n in (2, 18, 30))
assert 3**16 <= 2**26 < 3**17 and 5**11 <= 2**26 < 5**12
for m, b, k, primes in ((3**17,5,2*3**16,(2,3)),
                         (5**12,3,4*5**11,(2,5))):
    assert pow(b,k,m) == 1 and all(pow(b,k//p,m) != 1 for p in primes)
assert 2*3**16 > 10000 and 4*5**11 > 27225

def orbit(b, m):
    ans = [1]
    while (x := b*ans[-1] % m) != 1:
        ans.append(x)
    return ans

for m, a, b, f in ((8,2,2,1),(13,3,4,2),(533,24,20,5),(17056,24,40,3)):
    A, B = orbit(3,m), orbit(5,m)
    h = Counter((x+y) % m for x in A for y in B)
    assert (len(A),len(B),max(h.values())) == (a,b,f)
for p,b,k in ((13,3,3),(13,5,4),(41,3,8),(41,5,20)):
    assert pow(b,k,p) == 1 and pow(b,k,p*p) != 1

path = Path(sys.argv[1])/"a303656-stage-L20-ranked/replay_L20_shared_product.py"
raw = path.read_bytes()
assert sha256(raw).hexdigest() == "295395600b01516fda98fa9ee16a5c44bb52e4701f4d8ddefc6f1f2f1378fca6"
s = raw.decode()

def edit(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

edit("theta = 1-F(1,117)-F(19,72*533)",
     f"theta3 = F({theta3.numerator},{theta3.denominator})\n"
     f"theta = F({theta5.numerator},{theta5.denominator})\n"
     f"nu = F({nu.numerator},{nu.denominator})")
edit("F(38029,38376), F(20005,80008)",
     f"F({theta5.numerator},{theta5.denominator}), F(20005,80008)")
edit("r({frac(theta)}*M*(1/a+1/b))",
     "r(M*({frac(theta3)}/a+{frac(theta)}/b))")
edit("r({frac(mu+high)}*T-{frac(mE)}*(T-M)+{frac(3*pure/4)})/b, T/(2*c*l-1)",
     "r(4*(F(1,27226)+1/a)*(F(3,8)*T-{frac(nu)}*(T-M)))/b"
     "+r(F(4,13)*T)/b, T/(2*c*l-1)")
key = 'src = swap(src, edits_old, "\\n".join(f"    ({a!r},{b!r})," for a,b in new_edits))'
old = "+ r(F(9,8)*S)/(F(621,1000)*c))**2"
new = "+ r(F(9,8)*S)/(F(621,1000)*c)+r(2*S)/(F(621,1000)*c))**2"
edit(key, f"new_edits += (({old!r},{new!r}),)\n"+key)
edit("Counter(), Counter(), F(0)", "Counter(), Counter(), F(15*Z,128)")
edit("erase += F(c1)/(8*s)", "erase += (F(7,16)*c1+F(1,32)*c2)/(2*s)")
edit("assert erased==[F(852951533,24),F(3973558421,160)]",
     "assert erased==[F(111871036799,1536),F(69196751997,1280)]")
edit("assert R==[F(420634523659,7680),F(271869433267,6400)]",
     "assert R==[F(8388989389,480),F(42414005061,3200)]")
edit("delta=F(1,4)", "delta=F(1,2)-F(1,2**50)")
edit("k=F(3,2)*(1-delta*rho)", '''k=F(3,2)*(1-delta*rho)
h=F(8,5)+F(17,2)*delta
red=F(3,4)-delta/4
assert min(A0,B0)>2**28 and min(A0,B0)>32
assert p.count("{cls}(3*Z,4)")==2
p=p.replace("{cls}(3*Z,4)",f"{{cls}}({red.numerator}*Z,{red.denominator})")''')
edit("{{cls}}(149,40)", "{{cls}}({h.numerator},{h.denominator})")
edit("assert all(F(3*Z,4)+t/2>x", "assert all(red*Z+t/2>x")
edit("131034756500475013,131002638777835982",
     "127258957520615245,127226839797976214")
exec(compile(s, "<actual exponent phase replay>", "exec"), {"__name__":"audit"})
