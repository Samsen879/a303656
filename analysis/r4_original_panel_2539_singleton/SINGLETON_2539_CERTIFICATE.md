# Exact original-fingerprint singleton at cutoff2539

## Current strongest completed claim

Fix the literal original integer

    N0=3^540+5^270+7986363.

Let S contain the570 distinct integers `3^(5+18u)+5^(200+9v)` with0<=u<=29 and0<=v<=18. Define

    L=max(S)+1,
    TOP=min(3^545+5^200,3^5+5^371),
    P={p prime:p=3 mod4,p<=2539}.

**Finite theorem, established by two complete independent core implementations:**

> For every integer n with L<=n<TOP, if `v_p(n-s)=v_p(N0-s)` for every s in S and every p in P, then n=N0.

There is no parity restriction. P has189 primes, so the table has107,730 entries. This is the complete native ordinary window, not a small search interval around N0.

The earlier2591 and2647 singleton certificates remain valid historical controls. The completed2539 result is stronger. No claim that2539 is the first singleton cutoff is made.

## Mathematical reduction to finite scalar sieving

Put `E_p=max_s v_p(N0-s)` and `M=product_p p^E_p`. Equality of the table forces n=N0+Mt. If a row has lower valuation than E_p, that valuation is automatically unchanged. The maximum rows retain exact valuation E_p exactly when

    ((N0-s)/p^E_p)+(M/p^E_p)*t !=0 modp.

The coefficient is invertible modulo p. This also covers E_p=0, when all rows are maximum rows. Hence the full table is exactly equivalent to one allowed-digit set for t modulo each p, together with the coarse progression. There is no appeal to factorization of any huge residual.

Here M has246 digits. Exact ceiling/floor calculations give

    -886314289907 <= t <=40799886287017,

with41,686,200,576,925 possible scalar integers before filtering.

## Six-column CRT compression and interval completeness

The six columns331,443,463,503,523,563 have E_p=0. Their allowed residue sets are combined in two groups:

| group | modulus | number of allowed residues |
|---|---:|---:|
|331,443,463|67,891,079|891,000|
|503,523,563|148,107,847|5,144,880|

Their product D is10,055,201,541,196,913. For a left residue a and right residue b, define

    A=P2*((a*inverse(P2,P1)) modP1),
    B=P1*((b*inverse(P1,P2)) modP2).

Then A+B is the CRT solution modulo D. Both weighted lists contain distinct residues in[0,D). The scalar interval has width less than D and lies inside(-D,D). Therefore a pair represents at most one admissible t. Since0<=A+B<2D, every admissible pair belongs to exactly one of the three closed sum intervals

    kD+t_min <= A+B <= kD+t_max, k=0,1,2.

No other k can occur. This proves the completeness of the two-list reduction and prevents duplicate representatives.

The exact match totals in the three intervals are

    37,315,427;
    18,967,119,545;
    13,664.

Their sum is19,004,448,636. Both independent engines visited this exact full set and retained only t=0.

## Implementation1

`cutoff2539_prepare.py` constructs phase shifts by direct powers and primes by exact trial division. It computes individual valuations to obtain E_p, then constructs forbidden scalar digits by inverses. It sorts the weighted lists and generates closed B ranges using independent lower/upper binary searches. The binary range record is24 bytes: A, inclusive-start index, exclusive-end index, and the signed shift.

`cutoff2539_mitm.cpp` consumes every generated range and applies all remaining columns using literal char masks. It verifies the total match count against the preparation's exact total. Full run:19,004,448,636 matches,125.816 seconds, survivor[0].

## Implementation2

`cutoff2539_reverse_prepare.py` regenerates every input. It constructs phase powers by multiplication recurrence, primes by an Eratosthenes sieve, and E_p by iterated division of the maximal surviving residue rows. It derives allowed digits by direct coefficient evaluation, not by the first program's inverse-mask routine. It independently regenerates the two CRT lists in the reverse orientation.

`cutoff2539_reverse.cpp` takes5,144,880 outer residues and891,000 inner residues. It creates no range file and uses no first-program pass function. Four monotone pointers traverse the two sorted arrays online to produce the prefix, central, and suffix intervals. Its filters use packed64-bit permission masks. Full run:the same19,004,448,636 matches and the same three layer totals,164.029 seconds, survivor[0].

Only after both full runs were complete were the specifications, exact totals, survivors, and regenerated array hashes compared. They agreed. The programs share the frozen mathematical problem; they do not share a parser, interval enumeration, valuation-generation routine, or mask-generation implementation.

## Endpoint and overflow audit

- n<TOP is implemented as `t_max=(TOP-1-N0)//M`; n>=L uses the exact ceiling `t_min=-((N0-L)//M)`.
- Binary-search implementation1 uses the left insertion point at the lower bound and the right insertion point at the upper bound.
- Pointer implementation2 uses `>=lower` and `>upper`, so the same closed endpoints are preserved. It asserts the interval ordering on every outer row.
- The preparation verifies the interval width is less than D and `-D<t_min<t_max<D`.
- Weighted products are reduced before multiplication: `(a*inverse modP1)*P2`, and similarly for B. The unreduced a*inverse products are less than max(P1,P2)^2, below2^63.
- Both implementations verify `2D+abs(t_min)<2^63`. Every subsequent sum, subtraction, pointer comparison and normalized scalar is inside signed64 range.
- All large N0, phase values, M and valuation calculations occur in Python exact integers. No floating point affects membership; elapsed seconds are runtime measurements only.
- Binary arrays are explicitly little-endian. The tested host is little-endian; the second engine rejects a different byte order.

## Original positive anchor and consequence for infinity

The surviving integer is the original N0, not a nearby constructed target. Its rank19 shift is `3^23+5^209`. The following actual coordinates satisfy `N0=3^23+5^209+a^2+b^2` and gcd(a,b)=1:

    a=599897200366067856329526934199224695322220806134214082693321720455211399614784968069852428907134472952975626257745763245963297714
    b=286669866991340395471136606258910668277187414441475385063186268622794227145581448166532975043313964296564389381268813176748259071

`cutoff2539_check_result.py` recomputes M and every entry of the107,730-item table from literal integers and verifies this identity. Thus an infinity target in this window cannot share the original2539 fingerprint. The same follows at every larger cutoff. This does not decide whether the original general minimum is7,14,or19.

At cutoff883, a large same-table reservoir remains. The present upper boundary does not construct or rule out an infinity target there. If the native n mod8 constraint is dropped, the separate parity-escape control gives a trivial infinity example; that example must not be substituted for the parity-preserving question.

## Complete replay

Run from this directory with Python,numpy and a C++17 compiler:

    python cutoff2539_prepare.py
    g++ -O3 -std=c++17 cutoff2539_mitm.cpp -o cutoff2539_mitm
    ./cutoff2539_mitm > cutoff2539_mitm_result.json
    python cutoff2539_reverse_prepare.py
    g++ -O3 -std=c++17 cutoff2539_reverse.cpp -o cutoff2539_reverse
    ./cutoff2539_reverse > cutoff2539_reverse_result.json
    python cutoff2539_check_result.py
    python cutoff2539_compare.py

The binaries, residue arrays and headers are deterministic intermediate products of the source preparations. They need not be shipped; regeneration takes seconds. Result JSON timing fields vary on replay. Only the input-generating sources are tracked here. The independent replay regenerates large arrays and output JSON in the working directory.
