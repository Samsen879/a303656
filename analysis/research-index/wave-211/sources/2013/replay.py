def mul(z, w):
    x, y = z
    a, b = w
    return x*a-y*b, x*b+y*a

def gpow(z, k):
    w = (1, 0)
    while k:
        if k & 1:
            w = mul(w, z)
        z = mul(z, z)
        k //= 2
    return w

def norm(z):
    return sum(x*x for x in z)

def vbar5(z):
    k = 0
    while True:
        w = mul(z, (2, 1))  # divide by 2-i
        if any(x % 5 for x in w):
            return k
        z = tuple(x//5 for x in w)
        k += 1

s, t = 3**1176+5**8, 3**2352+5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
M, D, w, k = 65016, 629, 191, 792
a, b, vstar = 1200991, M, 48762
A = a*M

# Lift the chosen 5-direction, then join it to the two packet roots.
P, r = 5, 2
for _ in range(1,k):
    r += P*((-(r*r+1)//P)*pow(2*r,-1,5) % 5)
    P *= 5
omega = r + P*((w-r)*pow(P,-1,D) % D)
L = P*D
assert (omega*omega+1) % L == 0

z = vstar + M*((J*pow(b,-1,a)-vstar)*pow(M,-1,a) % a)
v = z + A*((J*pow(b+a*omega,-1,L)-a*omega-z)*pow(A,-1,L) % L)
u, rem = divmod(J-b*v,a)
assert rem == 0

plus, minus = (u+a,v+b), (u-a,v-b)
num = mul(plus,gpow((3,-4),k))
assert all(x % P == 0 for x in num)
other = tuple(x//P for x in num)

assert other != plus and norm(other) == norm(plus)
assert all((x-y)%(2*M) == 0 for x,y in zip(other,plus))
assert all((x-w*y)%D == 0 for x,y in (plus,other))
assert (vbar5(plus),vbar5(other)) == (0,k)

n = s+49*norm(plus)
assert n-t == 49*norm(minus) > 0
assert (n%216,n%343,n%43) == (71,341,20)
a2,b2 = ((x-y)//2 for x,y in zip(other,minus))
u2,v2 = ((x+y)//2 for x,y in zip(other,minus))
assert a2*u2+b2*v2 == J
assert all((x-y)%M == 0 for x,y in zip((a2,b2,u2,v2),(a,b,u,v)))
