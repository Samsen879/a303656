from fractions import Fraction as F
from math import isqrt

def factors(n):
    result = []
    d = 2
    while d*d <= n:
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        if e:
            result.append((d,e))
        d += 1
    if n > 1:
        result.append((n,1))
    return result

def oriented_orbits(m, z):
    f = factors(m)
    assert all(p%4 != 3 or e%2 == 0 for p,e in f)
    veto = [(p, next(i for i in range(1,p) if i*i%p == p-1))
            for p,e in f if p%4 == 1 and p <= z]
    count = 0
    for x in range(1,isqrt(m)+1):
        y = isqrt(m-x*x)
        if x*x+y*y == m and all((x-i*y)%p for p,i in veto):
            count += 1
    mark = int(any(p>z and p%4==1 for p,e in f))
    return count, mark

s,t = 3**10+5**4, 3**8+5**8
z,X = 10**4,49*10**8
assert s%343 == t%343 == 335

for r,targets in (
    (71,  (2944230407,2940377831,2940155567,2940970535)),
    (179, (2962641275,2941007579,2940711227,2940118523)),
):
    assert len(set(targets)) == 4
    A0 = AS = AT = AST = union = double = 0
    for n,(left,right) in zip(targets,((0,0),(1,0),(0,1),(1,1))):
        assert 3*X//5 < n <= 4*X//5 and n%216 == r
        assert (n-s)%343 == (n-t)%343 == 49
        assert (n-s)%43 and (n-t)%43
        a,l = oriented_orbits((n-s)//49,z)
        b,h = oriented_orbits((n-t)//49,z)
        assert (l,h) == (left,right) and (a,b) == (1+l,1+h)
        A0 += a*b
        AS += l*a*b
        AT += h*a*b
        AST += l*h*a*b
        union += int(l or h)
        double += l*h
    boolean = A0-F(AS+AT,2)+F(AST,4)
    assert (A0,AS,AT,AST,boolean) == (9,6,6,4,4)
    assert A0-boolean == union+2*double == 5

assert 3*F(355,226)*(1-F(81649,100000)) < F(865,1000)
print("both physical slices, four mark categories, and signed excess passed")