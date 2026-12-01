from math import comb

t = 5**10
a = 3**540 - 3**113 + 7986363
J = [
    1262378016842056331057095518900,
    11537212789122740103355209,
    96681450538372321944,
    73537484158587515568781932781316410294422,
    1112708390335816053880288912559075518,
    3232120046333129426631037033169,
    5381284837157576560703925766973939987866125002085904,
]

def mul(f, g):
    h = [0]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            h[i+j] += x*y
    return h

def ev(f, x):
    r = 0
    for c in reversed(f):
        r = r*x+c
    return r

def signature(x):
    v = (x & -x).bit_length()-1
    return v, (x >> v) % 8

j = [sum(comb(k,i)*J[k]*(-t)**(k-i) for k in range(i,7))
     for i in range(7)]
g = [1]+[0]*26+[a]
g[7] = -1
F = mul([-1,t], mul(g,j[::-1]))
assert a % 2 == 1  # G mod 2 is coprime to G' = X^26.
assert j[6] % 128 == 16 and j[5] % 8 == 1
assert F[1] % 2 == 1

def gsquare(f, modulus):
    r = [x % modulus for x in mul(f,f)]
    r += [0]*max(0,27-len(r))
    for k in range(len(r)-1,26,-1):
        r[k-7] = (r[k-7]+r[k]) % modulus
        r[k-27] = (r[k-27]-a*r[k]) % modulus
    return r[:27]

basis = []
for i in range(7):
    monomial = [int(k == i) for k in range(27)]
    r = monomial
    for _ in range(151):
        r = gsquare(r,2)
    assert gsquare(r,2) == monomial
    basis.append(r)

kept = []
for mask in range(1,128):
    r = [sum(basis[i][k] for i in range(7) if mask >> i & 1) % 2
         for k in range(27)]
    h = gsquare(r,4)
    if any(h[8:]) or h[7] % 2 or -sum(h) % 4 not in (0,1):
        continue
    assert not any(r[4:]) and sum(r) % 2 == 0
    kept.append(mask)
assert kept == [5,17,20,65,68,80,85]

# Lift F(z)=Y with z divisible by 2 in Z_2[sqrt(2)].
# The derivative is the odd scalar F'(0) modulo 2.
def lift(Y, bits=19):
    x, z = 0, 0
    for k in range(bits):
        M = 2**(k+1)
        u, w = 0, 0
        for c in reversed(F):
            u, w = (u*x+2*w*z+c) % M, (u*z+w*x) % M
        assert (Y[0]-u) % (M//2) == (Y[1]-w) % (M//2) == 0
        x += (Y[0]-u) % M
        z += (Y[1]-w) % M
    return x,z

b, zero = lift((0,0))
assert zero == 0 and b % 128 == 112
assert ev(F,b) % 2**19 == 0
K = [0]*(len(F)-1)
K[-1] = F[-1]
for i in range(len(K)-2,-1,-1):
    K[i] = F[i+1]+b*K[i+1]
assert [c % 8 for c in K[:6]] == [7,0,1,0,0,6]

# True outer ordinates 64 and 2+sqrt(2), with their conjugates.
r, zero = lift((2**12,0))
u, w = lift((6,4))
assert zero == 0 and w != 0
L = mul([-r,1], [u*u-2*w*w,-2*u,1])
assert [c % 32768 for c in L] == [29248,4324,1644,1]
assert signature(L[0]) == (6,1)

# Correct reciprocal shape and positive rational sextic evaluation.
L = [-256,32,4,1]
assert signature(ev(L,b)) == (8,1)
# L(4u)/64 has a simple root u=1 mod 4. At that root F(4u)/4
# is 3 mod 4, so the depth-two ordinate is not square.
Q = [-4,2,1,1]
assert ev(Q,1)%4 == 0 and ev([2,2,3],1)%2 == 1
assert ev(F,4)%16 == 12

C, rem = divmod(ev([a]+[0]*19+[-1]+[0]*6+[1],t),441*39929)
assert rem == 0 and C.bit_length() == 832
print("seven mod-4 reductions, literal reciprocal constants, two controls")

# Independent rational-root residue gate at all depths 1..11.
# For s>=7, F(2^s u) equals F(0) mod 128.
for s in range(1,12):
    for u in range(1,64,2):
        v,unit=signature(ev(F,(1<<s)*u))
        if s<4: assert v==s
        if s==4 and u%4==1: assert v==5
        if s==6: assert (v,unit)==(4,3)
        if s>=7: assert (v,unit)==(4,7)
        if v%2==0 and unit==1: assert u%4==3
assert F[0]%128==112
print("rational gate residues check")
