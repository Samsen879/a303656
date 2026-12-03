# Independent R9-01 fixed-coefficient audit

Verdict: the scoped original-mother exclusion for every nonzero
integer exponent at fixed \(c=1103/1000\) is supported. The three
branches have different conclusion strengths.

## Independent arithmetic replay

`audit_r9_01.py` is a read-only audit of the extracted delivered
directory and the sibling `A303656_R9_01_replay.zip`. It imports
none of the delivered arithmetic implementations. It verifies the
archive SHA-256 and byte-compares all 164 extracted members. It
extracts and hashes the three original fields in memory, reconstructs
the original anchor through the divisor recursion for \(\Phi_n(3)\)
at the supplied small indices, and checks the complete receiver,
ordered products, direction, four inverse divisions and source
residues. This is arithmetic on published stock data. It does not
factor or search divisors of an unknown norm or assert primality
of the three stock integers.

The finite-field audit enumerates norm-one pairs by their square
coordinates, constructs one cyclic generator per characteristic,
uses its multiplications by exponent indices, and evaluates the
Möbius map by direct conjugate division in the finite Gaussian
field. This is distinct from the delivered direct per-phase power
recurrence and the delivered half-angle recurrence. It reproduces
the 27 complete ordinary residual-table digests, first roots, and
all 126,132 signed decisions. The two stored assignment formats
differ deliberately: the producer has 126,131 accepted pairs, and
the independent ledger includes the single null witness row.

Run from any directory. The ZIP is expected next to the extracted
directory.

```sh
python3 -I -B -O audit_r9_01.py /path/to/A303656_R9_01
```

## Proof audit

1. For a primitive norm-one phase \((X+iY)/h\), \(h\) is odd.
   For any \(p\mid h\), both coordinates are nonzero modulo \(p\),
   and \(w^m=(2X)^{m-1}w\) in the Gaussian algebra modulo \(p\)
   for \(w=X+iY\). Thus the exact primitive denominator of the
   signed power is \(h^{|n|}\). Conjugation handles negative powers.
   For a reduced Möbius coefficient \((a:b)\), its three transformed
   numerators are obtained by a linear map whose displayed inverse
   identities multiply by \((b^2-a^2)^2\). Therefore their gcd divides
   this fixed square, and the output denominator is at least
   \(h^{|n|}/2103^2\). The original integer positive circle bounds it
   above by \(\Omega/136\): \(\gcd(M_*,V_*)=34\) and the reduced
   norm-one denominator is odd. The exact power brackets are
   \[
   5^{63066}\le2103^2\Omega/136<5^{63067},\qquad
   8^{48271}\le2103^2\Omega/136<9^{48271}.
   \]
   Every nonunit phase has \(h\ge5\). The four units all miss the
   original signed \(L\) interval. This gives the full infinite
   tail cut without saying anything about rational roots there.
2. On the good finite characteristics, the primitive half-angle
   chart remains nonvanishing projectively, even at negative
   exponents, because conjugation handles inversion. The inert
   norm denominator is a unit. The cleared homogeneous coupling
   numerator has both structural anchor factors. Their divided
   values are nonzero exactly when the two signed angular
   derivative tests pass, because the omitted denominators are
   units. The ordinary tests and both anchor tests must pass at
   one prime. The audit independently recovered failure of both
   derivatives at \((p,n)=(7,-50)\); replacing \(n\) by \(|n|\)
   falsely accepts that prime. Prime 103 has zero Möbius determinant
   and is discarded. The 27 remaining primes exclude nonanchor
   rational coupling sources for 126,131 exponents. The original
   anchors are excluded by the actual signed window.
3. The only finite-field gap is \(-48271\). The bracket forces
   \(h\le8\); checking all primitive norm-one numerators at these
   denominators gives precisely four units and eight phases of
   denominator 5. The only phase in the signed \(L\) window is
   \((3-4i)/5\). It also meets the literal \(t\)-trace window, but
   its two negative-circle numerators have residues \((3,1)\)
   modulo 5. It cannot produce original integer roots. This
   closes the original mother predicate at that exponent while
   leaving its rational coupling question open.

## Original stock and endpoint scope

The original conversion uses \(L=b-13a,T=t-13d,M=b+13a,V=t+13d\),
the exact inverse divisions by 26 and 2, and the full receiver.
The independent audit rounds the literal trace radicals by comparing
their squared cross-term and obtains exactly the delivered signed
endpoint hashes. The algebraic \(F,\tau=3124\) anchor has exact
\(ek=N\) and lies below both physical windows.

The factor-free stock reduction follows from
\(V-T=26d\), \(V+T=2t\),
\(d=3^{22610-\tau}Je\), \(t=3^\tau(H/J)k\).
With \(\nu=v_3(T)\) and the actual height caps,
\(J=F\) requires \(\tau=\nu\le4732\),
and \(J=G\) requires \(22610-\tau=\nu\le4729\).
The central phase is consequently impossible in the physical
domain. Division by the exact common factor \(2\cdot3^\nu\)
gives coprime signed CRT moduli and original signs \(+T,-T\).
The unscaled modulus exceeds \(\lfloor\sqrt{\Omega}\rfloor\),
so there is at most one positive-circle integer lift per eligible
branch. The supplied in-window negative-circle control has two
eligible terminal phases, both exceeding that global height.
This rechecks the stock map and its controls without classifying
other negative-circle points. The original square and \(ek=N\)
remain requirements wherever the earlier exclusion does not apply.

The all-exponent theorem closes only this specified fixed
relation. Unrestricted SourceCoverage, arbitrary maps or repairs,
independent positive-circle phases, existence of a full original
integer witness, and rational coupling in the exceptional and
tail branches remain open. The separate real-winding claims are
outside this independent arithmetic audit.

## Small public selection and replay

`PUBLIC_FILE_SHA256SUMS` lists 15 files from the original archive
(129,212 bytes total). Preserve the relative paths. The theorem note,
general finite-field proof, growth proof, mother-gate proof, and
stock note provide the proof dependencies. Keep both finite table
implementations and the comparator. The example sextic verifier
stays because the producer imports its authenticated input loader.
The two multi-megabyte combined assignment files, generated large
constants, and private workbench logs can stay in the pinned archive,
since replay regenerates the numerical evidence.

The following exact shortlist was staged and tested using fresh
temporary output. Both signed assignment files and the residual
JSON regenerated byte-for-byte. Use Python 3.12.16 without `-O`
for the delivered original scripts, which use assertions.

```sh
sha256sum -c PUBLIC_FILE_SHA256SUMS
mkdir -p audit-output
python3 -B source_audit/verify_inputs.py \
  --authenticated-parent /path/to/authenticated-parent.json \
  --extract-to audit-output/fixed-inputs \
  --constants audit-output/constants.json \
  --receipt audit-output/sources.json
python3 -B replay_late.py \
  --inputs audit-output/fixed-inputs \
  --constants audit-output/constants.json \
  --output-dir audit-output/late
python3 -B root_experiments/stock_crt_direct_audit.py \
  --constants audit-output/constants.json --output-dir audit-output
```

### Pins

- Delivered R9-01 ZIP SHA-256
  `56f752693d58bf57fa8a1c9bc4257c55d635b22a9e785a435e3b55d4f2b14bf3`.
- Its embedded `MANIFEST_SHA256.json` SHA-256
  `75a74f5a600c2cb6b09949f40bf0672ed653bb8123390a842ffaf6b5578b1fd0`.
- Underlying public parent ZIP SHA-256
  `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`.
  The locally supplied JSON wrapper has different serialization
  from the published wrapper. All 293,248 characters of the
  normalized embedded ZIP encoding matched exactly, as did the
  declared filename and digest.
  [Immutable parent manifest](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/pinned-parent.json).
- Complete receiver hexadecimal SHA-256
  `484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf`.
- Canonical producer assignment (without terminal newline) SHA-256
  `d6f3e46ddb4f966c9f2cad7bd1293264097b2a0046d38bb6ad63afcc13e41dc5`.
- Delivered producer assignment file SHA-256
  `d267f9b9bcba25ef0c7778bf4f7654cc6bf09d9d0c6654a75b022472e4ad96dc`.
- Delivered independent signed assignment file SHA-256
  `049fa57605abc5f4b5d1c2e77c5605d9c7144b1305d2acb6f22f505fe62b7b6e`.
- For the archived raw-field pins and exact extraction chain,
  [immutable public extractor](https://github.com/Samsen879/a303656/blob/8fcbe8146302cfdbd4dc849e9e5ee168fe914e4a/analysis/q6c-native-divisor-circle-stock-inverse/extract_public_inputs.py).
