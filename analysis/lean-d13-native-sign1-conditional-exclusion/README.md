# Conditional exclusion for original D13 low-s j=10 (1,1)

`D13Conditional.whole_unit_excludes_native` is a conditional interface for
the actual original first sign. The whole endpoint is fixed at 16,001
and cannot be supplied by the caller. The proof identifies the exact
block selected by the route cover with the 3,635-bit block whose
primewise order is verified, and binds the native progression and
clip width to the pinned rank row. Given an eligible index, the proof
projects its original route to the finite incidence table, takes a
prime divisor from the selected block, and obtains exact order 5168.
The terminal premise gives an occurrence of the corresponding native
`u`. Whole coverage locates its original clip inside one authentic
reported group. Divisibility survives taking the grouped product and
reducing modulo block 31, contradicting a whole unit report.

## Explicit propositions

The caller supplies `eligible` as the intended original candidate
predicate and `terminals` as the actual lists of native `u` values by
original clip ID, with each occurrence retained. The following are the
complete semantic premises in the theorem. These are copied from
`Composition.lean`.

```lean
def CandidateAllocationComplete (eligible : Nat → Prop) : Prop :=
  ∀ x, eligible x →
    x < NativeD13.nativeSize ∧
    gatesAt NativeD13.lateGates NativeD13.firstU NativeD13.stepU x = true ∧
    ∃ rule ∈ NativeD13.actualRoutes,
      routeAt rule NativeD13.firstU NativeD13.stepU x = true ∧
      ∀ block ∈ NativeD13.stock, block.id ∈ rule.edge →
        ∃ p, PrimewiseOrder.IsPrime p ∧ p ∣ block.modulus ∧ p ∣ nativeU x

def NativeTerminalComplete (eligible : Nat → Prop) (terminals : Nat → List Nat) : Prop :=
  ∀ x, eligible x → ∀ p, PrimewiseOrder.IsPrime p → p ∣ NativeBlock31.modulus →
    p ∣ nativeU x → PrimewiseOrder.ExactOrder 3 p 5168 →
    nativeU x ∈ terminals (nativeClip x)

def AuthenticReceiptProducts (m : Nat) (terminals : Nat → List Nat) (rs : List Receipt) : Prop :=
  ∀ receipt ∈ rs,
    receipt.factor % m = exactProduct (intervalTerms terminals receipt.clip) % m
```

Here `nativeU x` is the decoded first value plus stride times `x` and
`nativeClip x` is `x / 2^39`. `intervalTerms` concatenates the original
terminal lists whose clip IDs lie in the receipt's half-open interval.
The reporter hypothesis is `reportNativeUnit claim original rs = some out`,
where `original` is the declared manifest. The checked reporter verifies
coverage, matching to that manifest, exact folding of the supplied
factors, and gcd one. Authentic identity of the manifest, the candidate
classification, terminal capture, and receipt factor semantics are
external. The stock-order fact is kernel-checked for every prime
divisor of block 31.

## Published negative control

The immutable [#2852 head](https://github.com/Samsen879/a303656/commit/92c222db65aeb79157985c1f0de3eccb0677ce10)
published the partial prefix `[0,14656)` with `[14656,16001)` missing
and whole gcd null. Its original rank and certificate bytes are in
`published/` with exact hashes in `SOURCE-PINS.json`. The replay uses
their recorded covered product as a single aggregate, checks its gcd
one and prefix geometry, and proves the real whole reporter rejects
this aggregate for every supplied manifest and claim. The aggregate is
a scope control. Individual receipt products remain outside this replay.
The separate small synthetic control checks a complete four-clip group
and demonstrates the generic semantic-receipt lemma.

## Cold replay

From the extracted bundle, run Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` and Python 3.

```sh
LEAN=/path/to/lean-4.28.0/bin/lean sh replay.sh
```

The pinned Elan toolchain works without setting `LEAN`. Replay checks
the source hashes, regenerates the control from the bundled public
snapshots, rebuilds all Lean modules, audits 88 declarations, and runs
both controls. The prior route and order source bundles are pinned
in `SOURCE-PINS.json`. The two reused proof files have their colliding
`NativeData` imports renamed to `RouteData` and `OrderData`.
