from math import gcd

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
J, M, D, w = (t-s)//196, 65016, 629, 191
f, a, p, q, vstar = 11, 1200991, 17, 37, 48762
assert (t-s)%196 == 0 and (w*w+1)%D == 0
b, A = M, a*M
z = vstar + M*((J*pow(b,-1,a)-vstar)*pow(M,-1,a)%a)
v = z + A*((J*pow(b+a*w,-1,D)-a*w-z)*pow(A,-1,D)%D)
u, rem = divmod(J-b*v,a)
n = s+49*((u+a)**2+(v+b)**2)
assert rem == 0 and (u+a-w*(v+b))%D == 0
assert n-t == 49*((u-a)**2+(v-b)**2) > 0
assert (n%216,n%343,n%43) == (71,341,20)

i, j, k0 = 2, 8, 238771
assert f*M*(i*q+j*p)-k0*D == 1
assert gcd(k0,f) == 1 and k0%M == 43723
gstar = (a//f)%M

for ell, mate, read in ((p,q,i),(q,p,j)):
    h, beta = pow(M,-1,ell), pow(f*mate,-1,ell)  # B=1
    for G in (0,1):
        alpha = G*pow(mate,-1,ell)
        lhs, kl = [0]*ell, [0]*ell
        for gx in range(ell):
            for by in range(ell):
                g, bb = (gstar+M*gx)%ell, M*by%ell
                x = (bb+f*w*g)%ell
                if g and x:
                    r = read*f*w*g-read*J*pow(x,-1,ell)
                    lhs[(r+alpha*gx+beta*by)%ell] += 1
        for x in range(1,ell):
            r = beta*h*x-read*J*pow(x,-1,ell)-alpha*h*gstar
            kl[r%ell] += 1
        aligned = (alpha*h+f*w*(read-beta*h))%ell == 0
        assert aligned == (G == 0)
        multiplier = ell*aligned-1
        assert len(set(x-multiplier*y for x,y in zip(lhs,kl))) == 1
        assert len(set(kl)) > 1
