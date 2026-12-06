s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
f, p, q, M, U, B, k0 = 11, 17, 37, 65016, 23, -22, 238771
D = p*q
assert f*M*(2*q+8*p)-k0*D == 1
assert 23**2+10**2 == D and (23-191*10)%D == 0

a, b, v = 1200991, 65016, 46761957961866
u, rem = divmod(J-b*v, a)
n = s+49*((u+a)**2+(v+b)**2)
assert rem == 0 and (u+a-191*(v+b))%D == 0
assert n-t == 49*((u-a)**2+(v-b)**2) > 0
assert (n%216,n%343,n%43) == (71,341,20)

cf = pow(D*M,-1,f)
for x in range(1,f):
    inverse = pow(x,-1,f)
    original = k0*pow(M,-1,f)*J*inverse + B*cf*x
    regrouped = cf*(x-J*inverse) - cf*U*x
    assert (original-regrouped)%f == 0

for ell, c in ((f,cf),(p,pow(f*M*q,-1,p))):
    beta = -c*U
    for h in (0,1):
        direct, curve = [0]*ell, [0]*ell
        for x in range(1,ell):
            for y in range(1,ell):
                Fx = x-J*pow(x,-1,ell)
                Fy = y-J*pow(y,-1,ell)
                linear = c*(Fx-Fy)-h
                phase = q*c*Fx+beta*(x-y)
                if linear%ell == 0:
                    curve[phase%ell] += ell
                for r in range(ell):
                    direct[(r*linear+phase)%ell] += 1
        assert len(set(x-y for x,y in zip(direct,curve))) == 1
