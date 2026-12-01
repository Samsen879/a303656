# Correct low-residual conic bridge, exact inverse, and a height guard

Let n>0, let integers a,b have L=a^2+b^2, and assume r=L-n>0. Put

S=ax+by, T=bx-ay,
U=S-nz, V=T, W=S-Lz.

The identity

L U^2+r V^2-n W^2 = Lr (x^2+y^2-nz^2)

holds for every rational triple x,y,z. Since Lr is nonzero, the transformation is invertible over Q:

z=(U-W)/r,
S=(LU-nW)/r,
x=(aS+bV)/L,
y=(bS-aV)/L.

Thus the original circle conic x^2+y^2=nz^2 is equivalent over Q to

L U^2+r V^2=nW^2.

The coefficient L is essential. One cannot replace this by U^2+rV^2=nW^2.

## Literal primitive rank-7 instance

Take q=25000, M'=49*39929=1211^2+700^2,
a=q*3^269,
b=(8*5^140-4*5^70-1)/3,
r=[q^2(3^113-7986363)+8*5^70+1]/9,
n=q^2 M' C,
L=a^2+b^2=n+r.

All quantities are integers, gcd(a,b)=gcd(n,r)=1, and r has 206 bits while n and L have 882 bits. Because q^2 M' is a known Gaussian norm, C is a Gaussian norm if and only if n is. Therefore any nonzero rational point of the displayed bridge conic gives, by the inverse matrix and Gaussian division by q(1211+700i), a rational Gaussian norm representation of C. Gaussian Euclidean cancellation converts it to actual integer coordinates without factoring C. The companion code implements that exact recovery and checks two true positive controls.

## Height guard, and its precise scope

For any integers U,V,W solving the bridge equation,

n(W^2-U^2)=r(U^2+V^2).

If g=gcd(n,r), then n/g divides U^2+V^2. A nonzero solution therefore has

U^2+V^2 >= n/g.

In the literal primitive instance g=1, so max(|U|,|V|)>=ceil(sqrt(n/2)). This guard applies after rational denominators are cleared; it prevents a small residual coefficient from being mistaken for a small-coordinate search problem. It does not assert nonexistence of a global point.

A proper gcd(r,C) would itself give a literal factor of C, which should be inspected for an odd inert valuation or a unitary 3-mod-4 divisor before using the bridge. For this literal residual gcd(r,C)=1, so that factor gate does not fire.

## Strict control against deleting L

For n=5 and a=b=2, L=8 and r=3. The true circle point (x,y,z)=(1,2,1) maps to (U,V,W)=(1,-2,-2), and

8*1^2+3*(-2)^2=5*(-2)^2.

But U^2+3V^2=5W^2 has no nonzero rational point, by the odd 3-adic valuation of 3 and nonsquareness of 5 modulo 3. Thus an impossible raw-r donor equation can coexist with an actual two-square n. This is an exact global counterexample to that shortcut, not merely a local positive example.

The literal C remains UNKNOWN until the correct bridge supplies a rational point, or a separate literal negative certificate is found.

## A shorter decoder through a forced primitive Gaussian multiplier

Assume gcd(n,r)=1 and normalize (U,V,W) to a primitive integer triple. Define

k=(U^2+V^2)/n>0.

The bridge identity makes k integral and gives W^2-U^2=rk. Moreover

gcd(U,k)=gcd(V,k)=gcd(W,k)=1.

Indeed a prime dividing k and any one of U,V,W is forced by the two equations to divide all three. Consequently U/V is a square root of -1 modulo k. Every odd prime factor of k is 1 modulo 4; if n is even, k is odd. For the latter claim, an even k would make U,V odd, so U^2+V^2=2 modulo 4 whereas nk is 0 modulo 4.

Let gamma=gcd_(Z[i])(k,U+iV). Primitivity ensures that each split prime power of k is selected in just one Gaussian orientation, so Norm(gamma)=k. Hence

(U+iV)/gamma

is an **integer** Gaussian representation of n. Gaussian cancellation against the known multiplier s+it, s^2+t^2=n/C, then gives integer coordinates for C. The function `recover_primitive` implements this route and passes genuine controls with k=1,2,13; the even-k control is kept because its exclusion requires n even.

### Literal k=1 is strictly impossible

There is already a local obstruction at 7. In this literal instance v_7(n)=2 and r=3 modulo 7. For any primitive integer bridge point, the identity U^2+V^2=nk and nonsquareness of -1 modulo 7 give

2*min(v_7(U),v_7(V))=2+v_7(k).

Thus both U,V are divisible by 7. Primitivity forces W to be a 7-adic unit; W^2-U^2=rk then forces v_7(k)=0 and (k/7)=(r/7)=-1. In particular k=1 is already excluded at 7. The same argument applies to primitive Z_7 points and must not be presented as an all-places local-global counterexample.

An independent elementary square-gap exclusion also holds. The residual r is odd and the exact check gives

n-floor(sqrt(n))^2 > r^2/4.

If k=1, then W^2-U^2=r. Therefore |U|<r/2, while V^2=n-U^2 would have to lie strictly above floor(sqrt(n))^2 and at most n. The verified positive square gap makes n nonsquare, so this half-open interval contains no integer square. This also covers U=0. It excludes the entire k=1 branch without factoring r or scanning U. No claim is made here about k>1.

### A finite certificate bound, conditional only on true representability

If C is a two-square integer, choose an integer representation x^2+y^2=n using the known multiplier. Among the four Gaussian unit rotations choose one with

S=ax+by >= ceil(sqrt(Ln/2)).

Its mapped integer bridge point has

k_0=L+n-2S <= L+n-2*ceil(sqrt(Ln/2)).

After primitive normalization, k=k_0/g^2 remains a positive integer no larger than this bound. Thus a genuine C representation always has a bridge certificate with k bounded explicitly as above. The bound is still enormous for the literal n; it is a finite equivalence and a check on candidate certificates, not a claim of a feasible exhaustive search.
