# CORE-X77 — Exact 3-adic selector bounds on a quadratic progression

Take every integer t >= 1, and put q=6t, n=1+q², e=v_3(q), and u=q/3^e. Here e>=1, u is even, and 3 does not divide u. The parameters of #3906 are B=K=1, h=0, m=6. Every legal shift S is at least 2, so B-S is negative. In particular there is no fixed rational square-offset shift.

## The exact d=0 reduction

For any c and d, the residual R=q²-3^c-(5^d-1) is 3 modulo 4 when c is even. Every such legal residual is positive and fails the two-squares test.

For d=0 and odd c<2e, v_3(R)=c, which blocks the residual. For odd c>2e, put j=(c-2e-1)/2. Then

    R = 3^(2e) [u²-3^(2j+1)].

Thus all successful d=0 choices correspond exactly to j>=0 with 3^(2j+1)<u² and u²-3^(2j+1) a sum of two squares. Equality is impossible since 3 does not divide u. Norm status is preserved in both directions by multiplication by 3^(2e), by the two-squares theorem.

In particular, on the infinite subfamily q=2·3^e (e>=1), j=0 is the only legal reduced exponent. It gives the explicit witnesses (a,b,c,d)=(3^e,0,2e+1,0). This varies unboundedly with e. For the entire subfamily q=16·3^e (e>=1), the policy d=0, c<=2e+1 fails. Its only remaining candidate c=2e+1 has residual 3^(2e)·253, with v_11=1 since 253=11·23. The policy can recover on those parameters by allowing c=2e+3, since 256-27=229=15²+2². Hence the cap at 2e+1 is a real restriction on the selector.

## Whole even columns at the same targets

Let d=2k, k>=1, and put s=v_3(k), w=k/3^s, J=s+1. Then A=25^k-1 satisfies

    v_3(A)=J,     A/3^J ≡ 2w (mod 3).

Indeed 25=1+3·8. If X=1+3^l a with l>=1 and 3 not dividing a, expansion of X³ gives (X³-1)/3^(l+1) ≡ a (mod 3). Iterate s times, then raise to w and use the binomial theorem modulo 3^(s+2).

Assume J<2e. If c is odd and c differs from J, the unique term of smallest 3-adic valuation in R=q²-3^c-A has valuation min(c,J), so v_3(R)=min(c,J). If c=J is odd and w≡2 (mod 3), R/3^J ≡ -1-2w ≡ 1 (mod 3), giving v_3(R)=J. If c=J is odd and w≡1 (mod 3), R is divisible by 3^(J+1), leaving its exact valuation to the actual target and column.

Consequently, whenever s is even, s+1<2e, and w≡2 (mod 3), the entire legal column d=2k fails. Every odd c in that column has exact odd valuation min(c,J), while even c is blocked modulo 4. These arguments exclude zero in the blocked columns. When s is even and w≡1 (mod 3), the only possible successful row in that column is c=J, including a possible zero there. When s is odd, odd c<J is blocked and odd c>J has even 3-adic valuation.

The obstruction grows with actual parameters. For q=2·3^e, let L=floor(log_25(q²)), or equivalently the largest integer with 25^L<=q². The columns k<=L are legal at c=0. One has L<=e because 4·9^e<25^(e+1). Thus 3^s<=k<=e<3^(2e-1), giving s+1<2e for every such k. Already k≡2 (mod 3) blocks floor((L+1)/3) whole legal columns at each such target. The same targets have the varying d=0 witness above.

The proof uses actual valuations at fixed n and a reduction by the square factor of the parameter. The whole quadratic progression remains open here, as do the full A303656 conjecture and its counterexample alternative.
