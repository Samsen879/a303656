# Sparse CRT proof

## Original geometry and stock

For the fixed receiver and key, put (F=44207255603145529268429377537)
and (E=633313F). The original denominator is (e=Eu) and the
inclusive height is (E_L <= e <= E_U). The original signed congruences
on (e) are (e=17 mod 32) and
(e=rho_{17}(1+3^{18}) mod 3^{19}), as pinned in #3021.
Every singleton in block 31 also has (u=1 mod 323) since its prime
has order 5168. The three classes and the inclusive height yield
```text
u=a+Di,
a=216177965505216053930993,D=12013134522912,quad
0 <= i <387009786.
```
The replay reconstructs these endpoints.

It also reconstructs the literal original dividend
```text
H=Phi_15504(3) * Phi_139536(3) / 5302369,
N=(3^69768+1)/(2H).
```
It checks the original dividend digest and (D_31 divides N/E),
where (D_{31}) denotes the authenticated block-31 stock. Any
singleton requires the exact condition (u divides D_31). Such a
divisor would make (k=N/e) integral. It would still have to satisfy
the original signed conditions including
```text
L^2=sigma-(gk-13He)^2,qM^2=L^2+52A.
```
The necessary modular tests in this certificate leave those equations
unchanged. The empty exact stock intersection rules out the singleton
before a true-square test is needed.

## Local square gate transfer

The published unit gate sets use (v=e/F). At a gate prime
(ell) where (F) and (633313) are units, the original
trace for a true integer quotient is (gN e^{-1}-13He mod ell).
It is a function of (e), so the gate transfers using
(v=633313(a+Di)), independently of the source's iteration phase.
For a unit (D mod ell), the allowed index residues are
```text
i=(v-633313a)(633313D)^{-1} mod ell .
```
At 17 and 19, the fixed residue is checked once because (D) is
zero there. The replay authenticates the same 3635-bit block-31
modulus and the original public residue source.

## Candidate decomposition

Construct two residue tables for the index (i).

| Wheel primes | Modulus | Rows | CRT constructions including intermediate rows |
|---|---:|---:|---:|
| 11, 23, 37, 47, 79 | 34,757,393 | 73,728 | 78,756 |
| 31, 41, 61, 89 | 6,900,259 | 52,800 | 55,410 |

Let their moduli be (m,q), and let (a_0,b_0) be table residues.
For each left row write (i=a_0+mt) with
0 <= t <= T=floor((387009785-a_0)/m).
Then
(t ≡  m^{-1}(b_0-a_0) mod  q).
Sort the values (m^{-1}b_0 mod  q) just once. The right rows
which can meet the left row lie in the cyclic interval
```text
[m^{-1}a_0, m^{-1}a_0+T](mod q) .
```
Because (T<q), at most two ordinary sorted subranges describe
the exact intersection. Each selected right row yields one actual
index. Both bounds are inclusive. The distinct CRT labels make
the mapping one-to-one. Swapping the two tables gives an independent
traversal of the same pairs. Exact 7 and 13 residue checks then
give the final 5,042 indices.

## Cost and validation

The complete replay uses 134,166 small CRT constructions, two sorted
rescalings of at most 73,728 entries, and at most 253,056 bisections.
At most 17 key comparisons per bisection suffice. The retained CRT
tables contain 126,528 rows and the scratch rescaling at most 73,728
rows at a time. Each of the two exact joined lists contains 6,343
indices. For the terminal stock check the cost is exactly 5,042
gcds and 5,042 remainders, each with a 3635-bit stock and a 78-bit
candidate. This is a scalar check of the sparse output.

There are 16,384 additional direct index checks in the small control
windows. They test the residue geometry only. The SHA-256 of the
sorted final indices is
`864947f49e1ba91f56acd6822e726b971a8627e551f08c3bb032a8ef0e7bf8c3`.
The hashed scalar stock-test stream uses canonical JSON arrays
`[index,gcd,remainder]` followed by a newline per row.
Its digest is
`41abe24a51907c52837dda1a733ba99606e59bd34bf98df1a297f15376c6b296`.
