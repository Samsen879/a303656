# Inductive certificates for the growing A303656 menu

The checker certifies every index of an independently specified integer
polynomial orbit. Its proof is over sparse integer polynomials. Replay
checks finite identities and the seed, with no target search.

## Certificate semantics

The target file `integer-polynomial-orbit-v1` gives a named integer
initial state, a simultaneous polynomial transition on that state,
and a polynomial output. The expected SHA-256 is supplied independently
on the command line. The proof's own target digest must also match.
Target expressions can reference only target variables. In particular,
the target recurrence cannot be defined using the certificate's
auxiliary witnesses.

The proof file `A303656-phase-induction-v1` gives auxiliary initial
values, two nonnegative exponent offsets, two positive exponent scales,
and a nonempty cyclic list of phases. Extended states have two
reserved power channels, initially `P3 = 3^offset3` and
`P5 = 5^offset5`. The checker constructs their transitions from the
phase's nonnegative increments `dc,dd`. The proof cannot override
these updates or the independent target transition. If the running
exponents at a step are `e3,e5`, the original label is
`(scale3 * e3, scale5 * e5)`. Distinct ordered exponent pairs
have their literal meaning even when the numerical shifts agree.

Each phase contains a list of polynomial invariants `I_j`, a simultaneous
auxiliary transition, two square-witness polynomials, and coefficient
lists for transport and readout. A polynomial is a list of
`[integer_coefficient, {variable: nonnegative_exponent}]` terms.
An empty list is zero. Floats, boolean integers, undeclared variables and
duplicate JSON keys are rejected.

For phase `r`, write `F_r` for its full state transition and `s` for
the next phase, including the last-to-first edge. With supplied polynomial
multipliers `M[j,i]`, verify coefficientwise

```text
I_s[j](F_r(x)) = sum_i M[j,i](x) I_r[i](x).
```

Also verify, with supplied multipliers `L[i]` and witness polynomials
`a(x), b(x)` in phase `r`,

```text
target(x) - a(x)^2 - b(x)^2 - P3(x)^scale3 - P5(x)^scale5
    = sum_i L[i](x) I_r[i](x).
```

The verifier evaluates every phase-0 invariant at the seed. The first
identity propagates their vanishing under each edge. Composition amounts
to substituting the preceding state map into the next multiplier matrix
and multiplying the matrices. Consequently any finite concatenation of
verified edges propagates the invariant vector, and induction covers every
index of the infinite orbit. In parallel the two reserved channels remain
literal natural powers. The second identity gives the exact original
representation with the absolute values of the two integer witnesses.
Both powers are at least 1, so every output is at least 2. Witnesses
may both vanish. A positive exponent increment anywhere in the repeated
cycle forces the sum of the original powers to be unbounded, proving
infinitely many distinct target values.

This is a sufficient proof format. An inability to provide polynomial
transport identities provides no negative information about the orbit.
The theorem covers the pinned target sequence, without any claim about
coverage of an arithmetic progression or all integers.

## Recurrence with alternating exponent growth

Independently define

```text
H(0)=2, H(1)=10, H(2)=34, H(3)=106
H(k+4)=34*H(k+2)-225*H(k)
N(k)=H(k)^2.
```

Its target state has four consecutive values `(h,i,j,l)). From power
channels `U=P3,V=P5` and auxiliary witness `w`, use the five invariants
that say the target state's four entries are the following and that
`w^2=UV`.

| Phase | h | i | j | l | Update of (U,V,w) |
| --- | --- | --- | --- | --- | --- |
| Even | U+V | 9U+V | 9U+25V | 81U+25V | (9U,V,3w) |
| Odd | U+V | U+25V | 9U+25V | 9U+625V | (U,25V,5w) |

These identities hold initially with `U=V=w=1`. In each transition
the next first three defects are the old second, third, fourth
defects. The fourth becomes 34 times the old third minus 225 times the
old first. The defect `w^2-UV` scales by 9 or 25. Both phases use

```text
h^2 - 2w^2 - U^2 - V^2
  = (h+U+V)*(h-U-V) - 2*(w^2-UV).
```

Thus all recurrence targets have the original witnesses

```text
a=b=3^ceil(k/2)*5^floor(k/2)
c=4*ceil(k/2)
d=4*floor(k/2).
```

In particular the chosen label cannot stay fixed, and the label growth
alternates between the two exponents. This construction has a positive
two-square residual at every index, and both square witnesses grow.
A separate one-phase control certifies zero residual for the orbit
`9^k+125^k`.

## Adverse controls

1. Swap just the two power/auxiliary updates. Their compositions are
   coefficientwise identical over a whole cycle, and both schemes have
   the same seed. It follows that even-index states are unchanged.
   At index 1 the altered rule picks `(a,b,c,d)=(5,5,0,4)`, whose
   shift 626 already exceeds target 100, and the full readout is 676.
   The valid rule picks `(3,3,4,0)`. The verifier rejects the first
   edge of the altered rule.
2. Add `P3-1` to one witness. It agrees at the seed and fails the
   polynomial readout identity.
3. Change the independently pinned target recurrence coefficient 34
   to 35. Target authentication rejects it before proof checking.

## Cold replay

Use Python 3.10 or newer with its standard library. This bundle was
tested with Python 3.12.16 in optimized mode. Ordinary integer-polynomial
induction proves soundness. A Lean compiler was unavailable.

Extract the ZIP and run the following in its root, with the
`regenerated` directory initially absent.

```sh
sha256sum -c SHA256SUMS
python3 -B -O demo.py --emit regenerated --expect fixtures/expected.json
diff -ru fixtures regenerated
python3 -B -O inductive_menu.py fixtures/orbit.json fixtures/proof.json --target-sha256 43c75e6dcd54cba8995f1653a6230336c5ae42efa4c4c8d4c31b74cf4bf19f52
python3 -B -O inductive_menu.py fixtures/orbit.json fixtures/mutant_swapped.json --target-sha256 43c75e6dcd54cba8995f1653a6230336c5ae42efa4c4c8d4c31b74cf4bf19f52
```

The last invocation must exit 1 with a first-edge transport rejection.
