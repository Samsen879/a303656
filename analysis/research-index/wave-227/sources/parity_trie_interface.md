# Frozen mathematical interface for a Codex parity-trie implementation

## Inputs and preconditions

1. An inert ordinary repair prime q>=7 and chosen exponent axis A in{9,25},
   with certified `v_q(A^ord_q(A)-1)=1`.
2. Fixed external phases and all retained gate reads. The chosen q-adic
   exponent coordinate u must remain Haar-uniform before the block is restored.
   EVERY retained constraint reading u must either join this bucket or be
   proved constant. Protected digits cannot silently be overwritten.
3. The true self gate. In a root phase it has a certified center tau satisfying
   `v_q(x_q-s(u))=1+v_q(u-tau)`; in a nonroot phase its valuation is always0.
4. A finite list of reader root words `(r,k,a modq^k)`. For each, the chosen
   axis orbit must have exact q-primary order q^k after fixing all other
   phases. A no-root reader can be omitted with its subgroup-membership
   certificate. Each included word must be labelled either:
   * an explicit avoid-root obligation, or
   * an actual full-gate rejection word, with an odd-valuation certificate
     valid throughout the fixed external phase.
   These two semantics must not be interchanged.
5. Maximum reader depth K. For exact mass, tau modq^K suffices. For an actual
   backfilled witness, obtain tau through at most depthK+2 and target digits
   through at most q^(K+3), together with the corresponding fixed other-axis
   data needed to evaluate the ordinary self map.

## Exact aggregation

Canonicalize a moduloq^k. Remove duplicate words and every word contained
inside another forbidden shorter word. The remaining words are pairwise
disjoint, by the laminar structure of q-adic balls.

In a nonroot self phase their exact raw removed mass is `sum q^-k`.

In a root self phase, for each word put `d=min(v_q(a-tau),k)`. Its exact
conditional mass, after imposing the TRUE self gate, is

    d<k even : 0
    d<k odd  : (q+1)/q^k
    d=k,k odd: q^(1-k)
    d=k,k even:q^(-k).

Let L be the sum. Return `conditional_survival=1-L` and
`raw_survival=(1-L)/(q+1)`. This raw number is the actual unnormalized Haar
integral of the self indicator times the declared reader obligations, for
this external phase. In the nonroot case it is `1-sum q^-k`.

For an exact weighted partition computation, retain this external-phase
function and all exponent-independent local normalizing factors. Replacing
it by the Boolean value1 is legitimate only for a support-existence question.
If reader obligations are stronger avoid-root constraints, the output is an
exact integral for that stronger subsystem and a lower bound for the original
reader norm gates, not their exact original partition function.

## Decision outputs

* `live`: raw_survival>0, with a backfilled ordinary exponent residue witness.
* `fiber_extinct`: raw_survival=0, with the prefix cover and every declared
  external pin. This is not an unconstrained or global extinction claim.
* `resource_limit`: no mathematical conclusion; preserve the unfinished
  bucket and all protected reads.
* `unsupported`: a mathematical precondition failed, such as an unaccounted
  reader, a nonordinary chosen axis, or unavailable target precision.

## Backfill contract and proof

A surviving off-center passing word already fixes an odd value of
`v_q(u-tau)` and therefore an even self valuation. Any continuation avoiding
the finite trie works. If the surviving part is central through depthK,
let d be the least odd integer at leastK. Read tau moduloq^(d+1) and choose

    u = tau + q^d modq^(d+1).

Then `v_q(u-tau)=d`, so the true self valuation is exactlyd+1, an even number
at mostK+2. All reader words depend only on u through depthK, hence remain
unchanged. The center precision requires the self target through q^(d+2),
at mostq^(K+3), because the ordinary map shifts valuations by1.

Convert u back to the selected exponent with CRT, preserving every declared
external phase. No ordinary-height bound follows merely from this CRT step.
The q7 six-reader example has K=2, uses u=343, self valuation4, and target
precision7^5, exactly attaining the two-extra-digit case.

## Infinite-tail extension

If an independently proved envelope gives at mostm additional readers at
each depthk>K, the entire omitted root union has raw Haar mass at most

    m/[q^K(q-1)].

Consequently a finite exact surviving mass S_K in this external phase gives
the rigorous infinite lower bound `S_K-m/[q^K(q-1)]`. To claim a uniform
external-history result this quantity must be positive uniformly over the
retained phase support. The envelope itself must cover ALL future readers;
a finite observed count is not an envelope. At the critical infinite Kraft
mass, finite positivity can coexist with zero infinite raw mass.
