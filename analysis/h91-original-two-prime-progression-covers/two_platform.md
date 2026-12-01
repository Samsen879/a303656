# Exact two-inert-prime cover of a proper infinite frozen H91 subfamily

This is a new infinite-family exclusion, not a cover of the full frozen orbit and not a tenth
positive. It stays on the literal E+St orbit, with all original 9/47/e73 conditions preserved.

Let

    A = 16035705152221914499,
    M = 23960370235154910841
      = 2939 * 2459 * 752383 * 4406527.

For EVERY ordinary integer u>=0, put t=A+M u and Z=Z_{E+St}. Then

    u even => v_752383(W(Z))=1;
    u odd  => v_4406527(W(Z))=1.

Both primes are 3 mod4. Hence W(Z) is never a sum of two integer squares anywhere on
this entire progression. Each of the two primes is a unit on the opposite parity, so this is
a genuine two-row odd-platform cover of the subfamily, not a single fixed-prime exclusion.

## Exact certificate

Let p=752383, q=4406527, gamma=39480499+2496966 sqrt250. Direct modular powering gives

    gamma^(2SM) = -1 mod p²,
    gamma^(2SM) = -1 mod q²,
    V(A)       = p*482168 mod p²,
    V(A+M)     = q*4289180 mod q²,
    V(A+M)     != 0 mod p,
    V(A)       != 0 mod q.

Since W is even, negating (X,Z) leaves W unchanged. Therefore V(t+2M)=V(t) modulo each
prime square. The two nonzero first-valuation residues repeat on every even/odd u, proving
the universal statement without sampling an infinite family.

The exact e73 gate is retained:

    gamma^S = 1 mod4259²,
    2(5V(A)-25)+73 = 4259*4017 mod4259².

All 47 negative gates and nine positive identities remain the frozen ones because t is an
ordinary nonnegative parameter of the original E+St family; no exponent or offset changed.
The short independent verifier additionally checks the explicit e73 residue.

## How the subfamily was constructed

The exact step orders and root addresses are

    p: d=11756=4*2939, roots [71,5127,5949,11005], all odd;
    q: d=9836 =4*2459, roots [1742,3484,6660,8402], all even.

Both primes have ordinary depth h=1 on the full orbit. An odd M containing the odd parts
of both orders and a single factor of each prime raises the return precision to p² and q²,
while retaining a two-parity W orbit. CRT chooses A to place one parity on each simple root
and to keep its first carry nonzero. Thus ordinary rows become rigid odd platforms only
after restricting to this proper progression. This is fully consistent with #2051: these two
primes do not cover the unrestricted t orbit.

## Reproduction

`python3 verify_two_platform_short.py ../sources/h91_crossphase.py`

The short verifier authenticates the source fixture but uses its own norm10 Pell powering
and the identity

    625W(Z)=(X²+44)²+1100,

independent of the source's norm250 coordinate implementation. It tests the two period
identities, both exact first carries, opposite-parity unit controls, prime status, and e73.

## Sharp actual countercontrol for the shared-coordinate bound

On the induced u-orbit, both step orders are exactly4 and both lifting depths are exactly2:

    gamma^(4SM) = 1 + p²*514817 sqrt10 mod p³,
    gamma^(4SM) = 1 + q²*464545 sqrt10 mod q³,

where this display uses gamma=39480499+12484830 sqrt10. The X coordinate is 1 in each
congruence. The target u-root sets are respectively {0,2} and {1,3} modulo4, each carrying
constant odd valuation1 below depth2. Thus the two rows cover all four addresses.

The common free coordinate is 2²=4 and the total root count is 2+2=4. This is an actual
arithmetic equality case: the sufficient non-cover inequality q^a>sum rho cannot be weakened
to >=. It also shows why the singleton theorem's two-blocker alternative is a real mechanism
on frozen subfamilies, although it does not demonstrate such a cover on the unrestricted
original t-orbit.

## Whole original orbit: disjoint divisor supports and an exact negative density

The complete root lists above give a statement for EVERY original t>=0, before any
subprogression is imposed:

    752383 | V(t) => t is odd,
    4406527 | V(t) => t is even.

In particular their product never divides V(t). The root sets were obtained by exhaustive
walks through the exact periods 11756 and 9836, not through an arbitrary finite t window.
Their completeness is certified because each step has that exact order.

Both primes have h=1 and nonsingular roots. On each active base address the exact law is
v_p(V)=1+v_p(j-xi), so the density of odd valuation on that branch is p/(p+1). The two
prime events are disjoint by the parity statement. Therefore the union has the exact natural
density, among the ORIGINAL H91 parameter indices t,

    p/((p+1)*2939) + q/((q+1)*2459)
      = 8738536342591 / 11699417733696224
      = 0.000746920619598238... .

Every index counted here is a true negative for W and hence for the candidate N+25=5W.
This is an exact finite-prime negative-certificate density for a particular H91 family.
It is not a global A303656 exceptional density, not the true full W-negative density, and
not an independence model. The remaining indices may have other odd inert factors.
