# An infinite H-square norm family that does not split the H91 fiber

Use the same cofactor and all six original orientations in
[#3208](https://github.com/Samsen879/a303656/pull/3208) and the
rational reciprocal-fiber criterion of
[#3258](https://github.com/Samsen879/a303656/pull/3258).
Put c=4B, s^2=-11, H=Q(s) and retain the root z of the original G.
We exhibit infinitely many positive rational B such that
D(c)=c^2+(178-40s)c+1 is genuinely square in H, and z^2-c is
locally square at the previously used place over 1721, but is not
square in F=L(z). The latter comes from a different place over 37.

Consider E:y^2=x((x-3080)^2+1100) with points

    P=(3125,3125)
    Q0=(63656543676/17833729, -2207312561271444/75311837567).

For Q on E set d=(x-3080)^2+1100, S=20y/d, and

    V=(x-3080) S^2/10 - 20,
    R=(20V-1780S)/(400-S^2),
    c=-RS/20.

Since S^2=400x/d, expansion gives
V^2=400+12320 S^2-11 S^4. The R formula and this equality give
(400-S^2)R^2+3560RS-400(11S^2+1)=0.
Thus R^2-11S^2=c^2+178c+1 and 2RS=-40c, which is precisely
D(c)=(R+Ss)^2. At Q0 this gives
R=4401/178, S=-386742340/158778401, and c=85102651917/28262555378.

## Exact local behavior of the entire coset

E has good reduction at 37 and 1721; the checker verifies the exact
orders of P are 14 and 434 respectively. Hence Q=Q0+[434k]P,
k any integer, reduces to Q0 at both of these primes. Both d
and 400-S^2 are units at the reductions, so c is defined and
has fixed reduction throughout the coset. The root table is

|p|sqrt(10)|sqrt(11)|z|c|z^2-c|
|---:|---:|---:|---:|---:|---:|
|37|11|14|13|8|13 (nonsquare)|
|1721|231|814|217|24|598 (square, root 702)|

The three roots in each row are simple and lift over Q_p, giving
embeddings of F by the irreducibility of G over L in
[#3250](https://github.com/Samsen879/a303656/pull/3250).
At 1721 the nonzero square lifts as well. At 37 any square root
of the unit z^2-c would be a unit and contradict its nonsquare
reduction. Thus over F the reciprocal quadratic is irreducible
and the odd invariant polynomial valuation survives as in #3253.

## Infinitely many positive parameters and exact scope

The good reductions at 7 and 19 have respectively 8 and 18 points.
Prime-to-residue-characteristic torsion injects under good reduction;
the two orders also exclude the other reduction prime from the
torsion order. Thus the torsion order of any rational point divides
2. As P is not its inverse, P is nontorsion.

For a fixed c, the pair R,S has at most two values since it is an
actual square root of the same nonzero D(c) in H. For nonzero S
the map back to x and y is unique: first recover V from R,S,
then x=3080+10(V+20)/S^2 and y=S*d/20. The coset therefore gives
infinitely many distinct c. In the compact real elliptic group
multiples of [434]P return arbitrarily close to the identity
infinitely often. The map is continuous near Q0 and c(Q0)>0,
so infinitely many of those distinct parameters are positive.

This proves that an H-square descended norm and one genuine local
square cannot replace the actual fiber test, even on infinitely
many positive rational parameters. It does not prove that some
fiber splits, that no rational fiber splits, or that the original
frozen integer cofactor exists.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -
