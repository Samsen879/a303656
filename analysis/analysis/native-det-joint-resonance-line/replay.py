from fractions import Fraction

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
M, D, w, f, a, vstar = 65016, 629, 191, 11, 1200991, 48762
p, q, b, A = 17, 37, M, a*M
assert a % f == 0 and (w*w+1) % D == 0
z = vstar + M*((J*pow(b,-1,a)-vstar)*pow(M,-1,a) % a)
v = z + A*((J*pow(b+a*w,-1,D)-a*w-z)*pow(A,-1,D) % D)
u, rem = divmod(J-b*v, a)
n = s + 49*((u+a)**2+(v+b)**2)
assert rem == 0 and (u+a-w*(v+b)) % D == 0
assert n-t == 49*((u-a)**2+(v-b)**2) > 0
assert (n%216,n%343,n%43) == (71,341,20)

i, j, k0 = 8, 23, 12*M
L0 = i*q+j*p
d = f*M*L0-k0*D
B = 9
assert d == M*B
assert Fraction(L0,D)-Fraction(k0,f*M) == Fraction(9,f*D)

for ell, mate, read in ((p,q,i), (q,p,j)):
    beta = B*pow(f*mate,-1,ell) % ell
    for G in (0,1):
        alpha = G*pow(mate,-1,ell) % ell
        lhs, kloosterman = [0]*ell, [0]*ell
        for g in range(1,ell):
            for b0 in range(ell):
                x = (b0+f*w*g) % ell
                if x:
                    h = read*f*w*g-read*J*pow(x,-1,ell)+alpha*g+beta*b0
                    lhs[h%ell] += 1
        for x in range(1,ell):
            kloosterman[(beta*x-read*J*pow(x,-1,ell))%ell] += 1
        aligned = (alpha+f*w*(read-beta)) % ell == 0
        assert aligned == (G == 0)
        multiplier = ell*aligned-1
        assert len(set(x-multiplier*y for x,y in zip(lhs,kloosterman))) == 1
        assert len(set(kloosterman)) > 1
