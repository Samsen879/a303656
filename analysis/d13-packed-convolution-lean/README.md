# Carry-free packed convolution in Lean 4.28.0 Std

## What is proved

For nonnegative lists `xs` and `ys`, zero-extend their coefficients
and define the ordinary diagonal

$$
C_k=\sum_{i=0}^{k} x_i y_{k-i}.
$$

`pack_convolve` proves the exact integer multiplication identity for
little-endian packing. `coeff_convolve` identifies each coefficient of
the resulting list with $C_k$. If $x_i\le A$ and $y_j\le B$, Lean proves

$$
C_k\le \min(|xs|,|ys|)\,A B.
$$

If that bound is strictly less than radix $R$, `digit_convolution`
proves that the quotient/remainder digit of the packed product is $C_k$.
The statement covers every $k$, using zero padding beyond the lists.

## The engine's word slots

For stock $M>1$, the engine takes reduced representatives in $[0,M)$,
sets $b=\operatorname{bitLength}(M)$ and $u=\min(|xs|,|ys|)$, then uses

$$
w=\left\lfloor\frac{2b+\operatorname{bitLength}(u)+63}{64}\right\rfloor,
\qquad R=(2^{64})^w.
$$

`shift_zero_iff` characterizes the bit length as the least number of
right shifts needed to reach zero, including input zero. This is the
mathematical count of the engine's loop on the smaller operand length.
`slot_bits_cover` checks the round-up to 64 bits. `engine_width_safe`
proves $u(M-1)^2<R$, which is the strict bound used by `engine_digit`.

`pack_word_slots` proves that concatenating padded slots of $w$
little-endian words packs exactly the same integer as radix $R$.
For nonempty operands, `engine_buffer_capacity` proves the exact
product fits $w(|xs|+|ys|-1)$ words. `pack_word_slice` proves that the
slice of $w$ words beginning at $w k$ evaluates to digit $k$.
Consequently `engine_buffer_mod` proves that the slice beginning at
$w(\mathrm{start}+j)$ followed by reduction modulo $M$ gives the
ordinary modular convolution at $\mathrm{start}+j$, assuming the
buffer represents the intended product. In the progression shift,
the preceding interpolation tool identifies that coefficient as
$h+j$.

These are unbounded integer and list theorems. The correspondence of
the C++ buffers to those lists, machine integer widths and overflow,
GMP import/export and multiplication, and production receipt
authenticity remain external. The replay uses synthetic arithmetic.

## Controls

The composite fixture uses $M=2^{32}+1=641\cdot6700417$ and two
coefficients $2^{32}$ per operand. The engine rule selects two words
per slot. The diagonal is $(2^{64},2^{65},2^{64})$ and the modular
outputs are $(1,2,1)$. The proof uses the concrete little-endian
buffer $(0,1,0,2,0,1)$ and applies the general slice theorem.

The insufficient-width fixture deliberately chooses one word for
operands $(2^{32},1)$ and $(2^{32})$. The first true coefficient is
exactly $2^{64}$, so its decoded digit is zero and the next decoded
digit is $2^{32}+1$ instead of $2^{32}$.

## Portable replay

The inspected source versions are pinned below.
[Progression source in #2957](https://github.com/Samsen879/a303656/pull/2957/files)
and [source references for #2968](https://github.com/Samsen879/a303656/pull/2968/files).

| Reference | SHA-256 |
|---|---|
| `fast_progression.cpp` | `f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608` |
| `progression_seams.cpp` | `05195b57cbae3cf4d2556b9f56bae6c7cb83876806b9dac87335cd046f5b275f` |
| Prior `D13-composite-interpolation.zip` | `7645c5f92c4d39901e1103882b45e591c9313ce2b70b0c50c2e0b8374a1c3f59` |

With Lean 4.28.0 on PATH, run `bash replay.sh`. With elan, use:

```sh
elan toolchain install "$(cat lean-toolchain)"
bash replay.sh
```

The source manifest includes the toolchain marker. The replay builds in
a clean directory and audits 28 declarations against the standard
kernel axioms.
