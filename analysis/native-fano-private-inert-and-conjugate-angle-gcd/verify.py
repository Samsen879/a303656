from collections import Counter
from math import gcd, isqrt, prod
from subprocess import run

def batch(numbers):
    data = str(len(numbers)) + "\n"
    data += "".join(f"{n:x}\n" for n in numbers)
    out = run(["./batch"], input=data, text=True,
              capture_output=True, check=True).stdout
    return [tuple(int(s,16 if i==5 else 10)
                  for i,s in enumerate(line.split()))
            for line in out.splitlines()]

# Shared powers must be removed completely. The toy also checks a
# genuine inert obstruction exposed by a private part of residue 3 mod 4.
assert batch([3**5*5,3**2*13,17**2]) == [
    (0,0,3,3,1,243), (1,0,4,5,1,9), (2,1,9,0,1,1)]
assert batch([189,45])[0] == (0,0,3,5,3,27)

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
T = 2*prod(p*p for p in P)
k = 8732953510580026147810689787569370037240378698023
for p in range(3,101400,4):
    if any(p%d==0 for d in range(3,isqrt(p)+1,2)):
        continue
    a = [pow(3,c//2,p) for c in C]
    roots = {x for v in a for x in (v,-v%p)}
    s = next(s for s in range(15) if (a[3]+2*s*s)%p not in roots)
    k += T*((s-k)*pow(T,-1,p)%p)
    T *= p
assert (T.bit_length(),k.bit_length(),k>>(73200-64),k%2**64) == (
    73201,73200,11018518487015651349,17396238690116892453)

A = [3**(c//2) for c in C]
b = 3**46189
H = 25+b**4
K = isqrt((isqrt(2*b**4+25)-b*b)//2)
assert 0<k<T and (K-k)//T==88
U = b*b+2*k*k
for i,p in enumerate(P,1):
    assert T%(p*p)==0
    for j,a in enumerate(A,1):
        r = (U*U-a*a)%(p*p)
        assert r and (r%p==0)==bool((i&j).bit_count()%2)

numbers = []
for t in range(89):
    z = k+t*T
    u = b*b+2*z*z
    assert H<25+u*u<=2*H and u%16==11 and u%3==2
    assert u*u-b**4==(2*z*b)**2+(2*z*z)**2
    numbers.extend((u+s*a)//2 for a in A for s in (-1,1))

rows = batch(numbers)
assert len(rows)==1246
W = Counter()
for i,(slot,square,bits,witness,mod4,shared) in enumerate(rows):
    assert slot==i and mod4==1 and shared%2
    assert bool(square)==(i%14==6)
    if not square:
        assert bits>=146326 and 0<witness<=23
        W[witness]+=1
assert W=={3:459,5:218,7:293,11:153,13:12,17:13,19:7,23:2}

def basis(values):
    vals = set(values)-{1}
    while True:
        L = sorted(vals)
        pair = next(((a,b,g) for i,a in enumerate(L) for b in L[i+1:]
                     if (g:=gcd(a,b))>1),None)
        if pair is None:
            return L
        a,b,g = pair
        vals.difference_update((a,b))
        vals.update(x for x in (g,a//g,b//g) if x>1)

shared = {row[5] for row in rows}-{1}
assert len(shared)==354
atoms = basis(shared)
assert len(atoms)==85 and max(atoms)==5301533
assert all(d%4==1 and d<101399**2 for d in atoms)
for x in shared:
    for d in atoms:
        while x%d==0:
            x//=d
    assert x==1

p = 86975743
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert (U*U-A[1]**2)%(p*p)==11241147*p
print("PASS: 1157 private nonsquares, 85 shared atoms, no shared inert prime")
