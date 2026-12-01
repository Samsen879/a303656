s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
a, b, v, f, M = 1200991, 65016, 46761957961866, 11, 65016
p, q, w = 17, 37, 191
D = p*q
u, rem = divmod(J-b*v, a)
n = s + 49*((u+a)**2 + (v+b)**2)
assert rem == 0 and (u+a-w*(v+b)) % D == 0
assert n-t == 49*((u-a)**2 + (v-b)**2) > 0
assert (n%216, n%343, n%43) == (71, 341, 20)
assert (w*w+1)%D == 0 and (23-w*10)%D == 0
assert 23**2+10**2 == D

for ell in (p,q):
    c = pow(f*M*(D//ell), -1, ell)
    for U in (0,23):
        beta = -c*U  # e=j0=1 and b_*=0 in this control
        for h in (0,1):
            direct, formula = [0]*ell, [0]*ell
            roots = 0
            for z in range(1,ell):
                r = c*(z-J*pow(z,-1,ell))-h
                formula[(beta*z)%ell] -= 1
                if r%ell == 0:
                    formula[(beta*z)%ell] += ell
                    roots += 1
                for Delta in range(1,ell):
                    direct[(Delta*r+beta*z)%ell] += 1
            # Equality at a primitive root. Vectors encode ell*hat(K).
            assert len(set(x-y for x,y in zip(direct,formula))) == 1
            assert roots <= 2
            if U == h == 0:
                assert formula == [ell+1] + [0]*(ell-1)
