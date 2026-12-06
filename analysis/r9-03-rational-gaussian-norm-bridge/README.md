# Exact rational norm transport and Gaussian denominator clearing

Let D>0 be a rational nonsquare and suppose m is a nonzero rational and
A²+4D=m²W. The two rational norm equations
R²−DS²=W and x²+y²=W have strictly inverse rational maps
```
x=(AR−mW)/(mR−A),  y=2DS/(mR−A)
R=(mW−Ax)/(A−mx),  S=2y/(A−mx).
```
The first denominator could vanish only if S²=−4/m². The second
could vanish only if y²=4D/m², excluded by the nonsquare hypothesis.
No individual coordinate is divided by, so zero coordinates are
allowed. Expanding the first norm numerator minus W(mR−A)² gives
−4D(R²−DS²−W); similarly the second map gives
−4D(x²+y²−W). The identity A−mx=4D/(mR−A) and the analogous
numerator identity show that the maps are mutual inverses.

If W is a nonnegative integer, take a positive common denominator
d and set alpha=d(x+iy). In the Euclidean ring Z[i], choose
g=gcd(alpha,d). Then z=alpha*conj(g)/(d*g) is Gaussian integral and
has norm W. The W=0 case is immediate. For W>0, let pi and its
conjugate have exponents a,b in alpha and exponent e in integer d.
The norm identity gives a+b≥2e. The exponent condition for
d/conj(g) to divide alpha/g is
max(a−e,0)≥max(e−b,0), which follows, including self-conjugate primes.
This gives an algorithm without integer factorization. Multiplication
by 1+2i takes an integral norm W to norm 5W; the reverse implication
equally follows by dividing by 1+2i rationally and clearing.

For the original H91 model set D=11, m=5, A=50Z²+9,
W=100Z⁴+36Z²+5, C=1308623625587, Q=1621 C².
A rational witness for W/Q in Q(sqrt(11)) scales to a witness for W
by multiplication by C(64+15 sqrt(11)). The original integer
target N+25 equals 5W. These maps are equivalences at the **same
actual** frozen Z. They provide no witness at a new native index.
A norm in a different relative extension or a witness in only one
completion is not an input to this algorithm. This result concerns
actual rational values, separate from the fixed cubic exclusion
in [#3525](https://github.com/Samsen879/a303656/pull/3525).

Offline: `python3 -I -B replay.py` with Python 3.10 or newer.
The controls include a distinct D=3 instance, nonintegral Gaussian
coordinates, zero coordinates, and rejection of a false witness.
