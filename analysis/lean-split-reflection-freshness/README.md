# Exact split reflection and freshness transfer

This standalone Lean 4.28.0 Std bundle formalizes reusable integer
arguments from draft #3557, fixed head
54b1bdd24365654e7fa53b13f489f51fc65e0533 on frozen main
21ca85cc4eb2058ea165ceedabeb60425532a54d. SOURCE_PINS.txt identifies
the verified immutable proof and replay files.

## What the declarations prove

* split_of_square normalizes a signed square root at an integer shift
  s>32. It takes the actual ordinary gcd c of 3(s−4) and 5(s−32),
  proves the coprime quotients are squares, and chooses positive a,b.
* factor_identity gives 2(n−s)=cLR, with L=bv−au and R=bv+au.
  On positive Pell coordinates R>0 and L>0 exactly when n>s.
  common_dvd proves every ordinary common divisor of L and R divides
  2ab if the coordinates have ordinary gcd one.
* signed_reflection proves the exact index −t−1 reflection, and
  reflected_left gives L_(−t−1)=−R_t. negative_address chooses that
  representative in [−k,−1] for a positive original stride k.
* copy_from_return needs a supplied ordered-state return modulo the
  desired modulus. It then constructs an address on the original
  progression with the same entire ordered residue as the reflected
  address. reflected_candidate yields the positive exact quotient
  q=L/d with 4F dividing q+1, where d=R_t.
* fresh_transfer takes an exact positive depth n on q and
  gcd(p,2abcd)=1. It proves gcd(p,R)=1 from the common-divisor lemma
  and transfers the same exact depth to n_j−s. Depth means
  p^n divides x and p^(n+1) does not. The arithmetic cancellation
  uses ordinary gcd and applies to composite p as well.
* lock_subprogression takes a supplied ordered-state return of
  length h modulo p^(n+1). From a base point e+k·i it keeps the exact
  depth at every e+k(i+h·t), without any coprimality restriction on
  the strides. Positive k and h give a positive new stride.
  height_mono lets positivity of the residual persist as well.

The bundle leaves the general construction of a period certificate
and the existence of a fresh inert prime to odd depth as separate
inputs. It establishes the exact transfer once those inputs are
available. It makes no split-label classification or general
representation claim.

## Native and adverse controls

For the literal published shift 52, the bundle checks ordered state
(12,100) modulo 121 at j=347536890. The residual is 110 modulo 121.
The 110-step period divides the published stride 89256597474000,
so every point of that progression has a positive residual of exact
11-depth one. Both matrix basis columns return after 110 steps mod 121.

A separately constructed reflection control at shift 52 uses
t=0, d=11, F=330 and modulus 14520. The 660-step return is checked
as six exact 110-step blocks. At j=659 the quotient is 1319 mod 1320
and has exact depth one at the fresh prime 227. The bundle checks
primality by its strict proper-divisor range and transfers that
depth to the original residual.

The adverse controls cover the shallow modulus 11, where 110 and 121
agree but have distinct depths, a nonprimitive factor pair whose
common divisor escapes 2ab, and the sign boundary at n=s=74.

## Cold replay

From the extracted bundle with official Lean 4.28.0 installed:

```sh
bash replay.sh
```

Set LEAN_BIN for a directly installed binary. The replay checks the
source manifest, builds in a fresh temporary directory, and compares
the checked declaration-level axiom log. The tested Linux x86-64
release commit is 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b.
The audit lists only propext, Classical.choice and Quot.sound.
