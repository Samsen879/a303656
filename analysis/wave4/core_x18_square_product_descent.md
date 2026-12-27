# Least-exception descent with simultaneous square divisibility

Public base: c4e1f03e1411086975bded959068b2dd1c652f10 (wave4/integration).
This note gives necessary conditions on a hypothetical least exception.

Let n be the least integer >1 without a representation. Fix integers
2 <= L <= T < n, B >= 1, and a squarefree product Q of primes p = 3 mod 4
coprime to B. Write D=BQ, and let H count the integers in [L,T] congruent
to n modulo D. Let S contain all distinct physical shifts 3^c+5^d <= T
with c,d nonnegative. A smaller set S also works if the omitted shifts
are independently ruled out throughout this progression and interval.

For s in S put P_s=gcd(Q,n-s). Define Z_s as 1 when s is itself in
[L,T] and congruent to n modulo D, and as 0 otherwise. Define C_s as the
number of m in [max(L,s+P_s^2),T] satisfying both m=n mod D and
m=s mod P_s^2. Then

    H <= sum_{s in S} min(ceil(H/P_s), Z_s+C_s).

Indeed, if m-s is a sum of two squares, every prime dividing P_s divides
m-s, as m=n mod D. For an inert odd prime p, p|a^2+b^2 forces p|a and
p|b, using that -1 is not a quadratic residue. Hence P_s^2 divides
m-s. A positive residual must be at least P_s^2, and a zero residual is
counted by Z_s. The two congruences are compatible since their moduli
have gcd P_s and P_s|n-s. Their joint period is DP_s. Equivalently, in
m=n-Dk the congruence is k=(n-s)/P_s times (D/P_s)^(-1) mod P_s,
with the modulus-1 case unrestricted. All successes for this shift,
including zero, are in this one class. Finally every one of the H
predecessors is represented by minimality.

In particular, when n is odd Z_s=0 for every shift, and simultaneous
product P_s > sqrt(T-s) removes a shift entirely. Even when all
individual panel primes are below sqrt(T-s), their product can remove
the shift. The positive count is computed using the least CRT residue
and the two interval endpoints, with no modulus BQ^2 needed.

## Consequence for the cost of covering a growing lower menu

Take L=2, and let K=|S| with S the full distinct physical menu up to T.
If BQ(K+1) <= T-1, then some shift s has gcd(Q,n-s) <= K.
The interval contains at least K+1 predecessors. Select K+1 consecutive
indices. Each shift with P_s>K can represent at most one of them,
including zero. In fact at least one of these indices must be
represented using a shift with P_s<=K.

For a set of inert primes all greater than K, call the set a witness
cover if each shift in S has at least one prime in the set of odd
valuation in n-s. Every such cover coprime to B has product greater than
(T-1)/(B(K+1)). Otherwise the preceding result forces a represented
predecessor using a shift with P_s=1, whose residual at n still needs
an odd-valuation inert prime outside the selected panel. The product
lower bound also holds for covers defined using divisibility alone.
Odd valuation is required when calling a prime an obstruction at n.

For example, fix 0<theta<1 and take T=floor(n^theta) >= 2 and B=1.
For any hypothetical least exception, covering this entire lower
physical menu by witnesses above K costs product > (T-1)/(K+1).
Here K <= (1+floor(log_3 T))(1+floor(log_5 T)), so the cost is
Omega_theta(n^theta/(log n)^2). If all primes in the cover are at most
z, the number of distinct primes must exceed
log((T-1)/(K+1))/log z. These bounds concern the same target n and its
actual lower shifts. They do not assume a bound on the radical of any
residual. Panels with smaller primes still obey the gcd condition
and the square-product inequality.

The remaining step is to derive, uniformly from exceptionality, an
economical witness cover or a violation of the square-product
inequality. Exceptionality supplies one odd witness per positive
residual but does not give the required sharing or prime-size mix.

## Targeted checks

The rows below use [L,T]=[2,T]. The final column lists all m on the
progression for which m-s is a sum of two squares, checked directly by
trying 0 <= a <= floor(sqrt(m-s)) for nonnegative residuals. These are
single-shift controls, with no assumption that n is exceptional.

| n | D | Q | s | T | P_s | H | Z_s | C_s | Hits |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---|
| 926 | 21 | 21 | 2 | 500 | 21 | 24 | 1 | 1 | 2, 443 |
| 905 | 42 | 21 | 2 | 400 | 21 | 9 | 0 | 0 | none |
| 100 | 21 | 21 | 4 | 99 | 3 | 4 | 0 | 1 | none |
| 53 | 14 | 7 | 2 | 49 | 1 | 3 | 0 | 3 | 11, 39 |
