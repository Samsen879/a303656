# All-prime local discriminant measures and exact inert-content reduction for H91

Use the original frozen bound and positive orientation of [#3164](https://github.com/Samsen879/a303656/pull/3164) and [#3168](https://github.com/Samsen879/a303656/pull/3168). Put C=11R+2A, where R=2+8j and A=50Z²+9. The identity C²−11F(R)=100W reduces the local question for p not dividing 110 to whether x²−W is 11 times a square, with x=C/10 affine of unit slope in j.

The full formula, including finite-window error from the disjoint valuation classes, is in the source. For W=p^e w, odd e=2h+1 admits only points outside p^(h+1) Z_p and only when 11 is a square unit. For even e=2h, the outer region similarly tests the unit 11. Inside put X=x/p^h and use the exact identity sum_X chi(X²−w)=−1 modulo p, obtained by counting the p−1 factorizations (X−Y)(X+Y)=w. Each root of X²−w mod p has unit slope and conditional square-class measure 1/(2(p+1)). The three exceptional primes 2,5,11 have passing proportions 1,127/150,11/24 respectively on this frozen orbit, with exact CRT refinements at 5 and 11 in [#3174](https://github.com/Samsen879/a303656/pull/3174).

When p≡3 mod4 divides W, A²=−44 mod p forces 11 to be a nonsquare modulo p (11 does not divide W here). Then v_p(W)=2 min(v_p(C),v_p(D)) for any integral solution. The pinned Pell recurrence gives W≡4026·10079 mod 10079² identically on t=3043+50788081u, u≥0. Thus the whole genuine progression is excluded, before looking at any R. On even-depth primes, divide C and D by the common product B of p^(v_p(W)/2); this gives the equivalent c²−11d²=100W/B² with Bc≡2A+22 mod88 and the exact original interval 2A<Bc≤11R_max+2A. Division does not change orientation or expand physical height.

The separate literal t=6982058, p=10079 depth-two case forces R≡7610 mod80632, and 5,041 normalized next digits (including two unresolved roots) pass. The source retains both an actual passing digit and an odd-depth-three rejection. Neither local pass nor even coordinate divisibility supplies a frozen integer witness. The original nine positives, 47 negatives, and e=73 are unaltered.

Replay:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_all_prime_discriminant.py | cmp ROOT_REPLAY.txt -
python3 -I -B root_check.py | cmp ROOT_CHECK.txt -
```
