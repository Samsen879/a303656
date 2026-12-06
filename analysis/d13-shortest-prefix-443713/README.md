# Shortest blocking prefix certificates

`ShortestBlock.lean` is a standalone Std-only verifier for arbitrary
finite ordered layers, equality-decidable state labels and a Boolean
transition predicate. The extractor keeps one path per live occurrence
in each input list. The state set for each transition is exact
(`advance_states`), and its row count is at most the next list's length
(`advance_size`). Probe order and ties affect the saved path alone.

The verifier checks a cut from the start to an empty terminal row.
Every allowed transition from a cut state must end inside the next cut.
The cuts may contain extra states. The certificate also supplies one
admissible path just before the terminal row. That path certifies every
shorter prefix, and the cut excludes every extension. Minimality is
with respect to the supplied gate order. The checker requires exact
coverage by the supplied stage lists for the intended physical problem.
A synthetic omitted-child mutation is rejected on input with a
genuine surviving path. An empty initial list has horizon zero.

## Original D=13 chart

[#3329 at 786a09904897261d94a8174170297047b35242db](https://github.com/Samsen879/a303656/blob/786a09904897261d94a8174170297047b35242db/analysis/d13-j1-443713-17-capped-order/SHA256SUMS.txt)
pins shallow j=1, original key (443713,17), state 1, receiver
1694572635. The receipt SHA-256 is
`aaf15afa0c45358110e1beaac4a2e66d6546b3bb4016a752e1a5eec99611fc8f`.
The stride 279072 is from the pinned source code in the same manifest.
The [#3016 handoff at 1a43c693f52966548e453250017e3fd3d3be2db7](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
pins the original physical e cut, denominator and N hash. The
separately authenticated F34 source supplies the original receiver
and signed L window. Their input digests are checked and the
compact Lean chart is regenerated.

Retain e = E*u, e*k = N and T = g*k - J*e with J = 13*F*G.
Clearing either original square z^2 = C - T^2 gives

    (e*z)^2 = -J^2*e^4 + (C+2*g*N*J)*e^2 - (g*N)^2.

On the actual class e = 1 mod 41 both scalar cleared residues vanish
mod 41. The kernel checks square cancellation at 41, so both cleared
residues must vanish mod 1681 whenever exact roots exist. For the same
e digit the lower gate admits only 1354 and the upper gate only 1.
The initial 41 states are 1 + 41*i for 0 <= i < 41. Equality transitions
require the same digit at both gates. The checked shortest prefix has
length two, with cut sizes 41, 1, 0 and prior path [1354,1354]. Each
individual gate also admits a projection within the exact physical
window, so neither gate by itself gives this exclusion. The published
state-1 stock computations are independent and are not replayed.

The exact inclusive u slice has first 308551509340593425749457, last
315187328417021586849041, stride 11441952, and 579955157688843
projected addresses. Lean proves the slice's membership equivalence
and the omitted-last negative control. For every address there, the
original signed roots are impossible under the literal quotient
e*k=N. The result does not give a stock count or cover the whole key.

## Cold replay

From an extracted source bundle, with Lean 4.28.0 Std, Python 3,
unzip and sha256sum on PATH, run:

```sh
sh replay.sh Q6cReceiverReconstruction-Std.zip Q6cNativeF34-Std.zip
```

The script verifies the two immutable archives and source manifest,
regenerates `Native443713Data.lean`, compiles from source in a fresh
directory and audits 20 declarations. Allowed axioms are `propext`,
`Classical.choice` and `Quot.sound`. The one-stage state propagation
and shortest-prefix audit use no generated theorem axioms.
