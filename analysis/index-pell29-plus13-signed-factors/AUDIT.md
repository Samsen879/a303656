# Isolated +13 on the literal second protected Pell-29 progression

This updates only the #772 -> #770 arithmetic edge. It keeps the original second R,M and k>=0, and the 47 previously verified signed protections. The function-field exclusions of #772 are separate. The first phase's whole-progression +13 obstruction is also separate. The new result is an exact unbounded exclusion within the second phase. It leaves the complement open.

Put eta=9801+1820 sqrt(29) and eta^(R+Mk)=y_k+w_k sqrt(29). The actual integer t+13 splits
```
t+13 = U V,    U=1+90 w_k^2,    V=13+450 w_k^2,
V−5U=8.
```
The recurrence preserves 4|w_k. Both odd factors are positive and 1 modulo 4, so their gcd is 1 and the number of distinct 3 mod 4 primes of odd valuation in each factor is even. A valuation-one witness in each factor therefore forces **at least four distinct** inert odd-valuation primes in the actual t+13. No assertion about the identity of the other two primes is needed.

## New second-factor local law

Take p=1283. The actual step eta^M has exact order h=641 modulo p, and eta^(Mh)=1+350p sqrt(29) modulo p². At this prime the equation U=0 is impossible because −1/90 is nonsquare. V=0 gives four possible signed pairs (y,w) modulo p from w²=−13/450 and y²=1+29w². The odd-order coset can meet at most one point of each antipodal pair. The two hits are k=196,441 modulo 641. The independent checker authenticates these roots by the order and the signed coordinates alone, without an exponent-range scan. On k=b+641j, respectively,
```
V/p = 403+603 j  (mod p)      first continuing j = 527
V/p = 185+680 j  (mod p)      first continuing j = 745 .
```
Both slopes are units. Raising the 641-step to p^(e−1) gives 1+350p^e sqrt(29) mod p^(e+1). Varying that next digit changes w by 350 y_k p^e and the leading V coefficient by the same nonzero slope 900·350 y_k w_k. So each branch has one continuing digit at every depth. The actual index 338003 has depth two; 231433246 has depth three. These are explicit passed/even and vetoed/odd controls for this prime only.

## Combination with the first factor on the original exponent clock

[#832](https://github.com/Samsen879/a303656/blob/548ca920b096546a5fb179868ccaf018c66f6074/analysis/pell29-newer-first-index-native-veto/README.md) already shows the two unit-slope U branches at p=19207 of tame period 291. The checker re-reads their exact first carries and confirms the factor assignment by the same four-point coset test. Its even-depth example at k=1098525 is retained as a local input. The other prior single-prime receipts are different offsets: #3384 treats +4, and #3387's executable tests +8.

The full integer clocks 291*19207^e and 641*1283^f are coprime at every finite e,f. Consequently:
- For all k=145152484890+4596605276511 j with j>=0, v_19207(U)=v_1283(V)=1. Every actual t+13 on this progression has at least four inert primes of odd valuation as above.
- For all k=17299529299431198+88286997545946777 j with j>=0, v_19207(U)=2 and v_1283(V)=1. This is a CRT refinement of the first even lobe of #832. Those actual integers all fail the second factor at 1283 despite passing 19207. This does not assert anything about the literal k=1098525 in #832.

Orders at the required prime powers prove constancy along both complete CRT progressions. The two original marker reads 2t+73 mod 4259² and t+36 mod 719² are checked at the class representatives and are inherited for the whole original progression.

For either of the two designated primes, a single tame branch has exact-depth-e density (p−1)/(h p^e) among k, for e>=1. Summing the odd depths gives total density 2p/[h(p+1)] for its two branches. The tail of depth>E is at most 2/(h p^E) in index density. At each truncation the two odd events combine by ordinary CRT, and the two geometric tails tend to zero. Thus the density of indices vetoed by **both** primes is 24642581/1150106870808, and by **either** is 11465142685/1150106870808. These are exact densities of specified index events only. The possibility of an isolated norm on the complement and the whole second progression's +13 status remain open.

## Replay

`python3 -I -B verify.py | diff -u EXPECTED.txt -`. Optional filenames in ANCHORS.json order authenticate immutable public sources and extract the #770 R,M literals without executing its verifier.
