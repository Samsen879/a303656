# A303656 independent audit, Wave 278

**Verified.** #2339 gives two distinct positive integers \(n=25+U^2\) in the original #1912 \(D=13\) contract, each passing all seven marked rows and all 42 inert reads. The two witnesses have different plus divisors \(d\). This is an existence result, with no classification of the family.

| Input | Immutable head |
|---|---|
| #2339, both seven-row certificates and literal axes | 541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24 |
| #1912, original contract and fixed-plus panel | f324e758c198af5167200ffcc394164373fe034c |
| Frozen main | 21ca85cc4eb2058ea165ceedabeb60425532a54d |

## The original chart and the two integers

Use \(B=3^{92378}\), \(C=3^{22610}\), \(A=(B-C)/2\), \(S=(B+C)/2\), and \(H=25+B^2\). Both witnesses have positive exact divisors \(a\mid A,\ d\mid S\). Put \(s=A/a,\ t=S/d\) and \(z=3-2i\). Solve
\[
 2\overline z\,w_0=(s-13a)+i(t-13d)
\]
in integer coordinates. With \(w_1=w_0+az,\ w_2=w_0+idz,\ w_3=w_1+idz\), the two offsets are perpendicular. The changes of twice the squared norm are \(2as=B-C\) and \(2dt=B+C\). Thus \(2N(w_j)\) at the four corners is \((U-B,U-C,U+C,U+B)\), where
\[
 26U=169(a^2+d^2)+s^2+t^2,\qquad U=B+2N(w_0).
\]
The two original signed Gaussian products \(2w_0w_3\) and \(2w_1w_2\) give the representations of the same \(n\) with powers \(3^{184756}\) and \(3^{45220}\), in both cases with \(5^2\). Their norms are \(U^2-B^2\) and \(U^2-C^2\), respectively. The second product minus the first is \((24+10i)ad\). The independent replay computes all four signed coordinates for each \(n\) and records their hexadecimal SHA-256 digests.

The norm trace, raw axes, exact heads, and original integer height check all agree.

| \((v_3(a),v_3(d))\) | \(d\bmod13\) | \(U\bmod 2^{32}\) | \(\lfloor10^{18}n/H\rfloor\) |
|---|---:|---:|---:|
| \((0,19486)\) | 4 | 1694572635 | 1975165424043182580 |
| \((22610,21179)\) | 9 | 337744603 | 1962447964874440035 |

Both satisfy \((U\bmod64,U\bmod3)=(27,2)\) and \(H<n\le2H\), equivalently \(B<U\le\lfloor\sqrt{2B^2+25}\rfloor\). Different tags distinguish \(U\), and positivity distinguishes \(n\). Both \(d\) have \(0<v_3(d)<22610\), and they differ even before any modulo-\(13\) check. Their exact hexadecimal hashes and the hashes of both \(n\) appear in the independent receipt.

For the original orientation gate, \(v_2(A)=4\), \(S\) is odd, \(v_{13}(A)=1\), and \(S\) is a 13-unit. The evenness part of the two coordinate numerators requires both \(a,s\) even. At 13, integrality forces \(13\mid a\). Then \(\alpha=a/13\) is a unit, \(s\equiv4/\alpha\), \(t\equiv9/d\bmod13\), and \(3s+2t=0\bmod13\) gives \(d\equiv5\alpha\bmod13\). The two witness axis pairs meet this exactly. Exchanging their plus axes fails this gate for both crossed pairs. Conjugating the fixed direction while holding either exact axis pair fixed also fails integrality. The dyadic check used all 64 odd residues for \(d\bmod128\): \(169d^2+t^2\equiv26\bmod128\) throughout. The resulting head gives \(v_2(a)=1\) and \(a/2\equiv\pm7\bmod16\), or \(v_2(a)=3\) and \(a/8\equiv\pm1\bmod16\). In the middle plus range, both \(d,t\) are divisible by 3, and the mod-3 head is equivalent to \(v_3(a)=0\) or \(22610\). These checks use the original chart with variable \(d\). [#1912 original fixed-plus contract](https://github.com/Samsen879/a303656/tree/f324e758c198af5167200ffcc394164373fe034c/analysis/analysis/xi-71-block-exact-product-join)

The exponent order is \((20748,45220,13260,184756,15708,20020,12540)\), and the prime order is \((73,1181,29,5501,53,956353,5301533)\). Both witnesses have this exact \(7\times7\) matrix of valuations \(v_p(U^2-3^e)\).

~~~text
1010101
0110011
1100110
0001111
1011010
0111100
1101001
~~~

Full integer division and square-precision residues independently give these entries. All differences are positive. At each of \(7,11,19,23,31,101399\) every one of the seven differences is a unit.

## Independent replay and negative controls

The published compact generator and literal-axis verifier both pass. The third implementation independently reads the validated 168-factor inventory, verifies the full product and pairwise coprimality by exact integer arithmetic, decodes the literal archived addresses, and evaluates plus factors with prime-step cyclotomic composition. It reproduces the two exact published \(a\) values and plus words byte-equivalently as integers. No primality of the 168 inventory factors or search-discovery assertion is needed. The checker does test primality of the seven marked primes, six inert primes and 13.

All 20 supplied archived candidates were independently reconstructed from their encoded addresses. All 20 pass the seven base congruences, both integer norm identities, direction, and both heads. Of those supplied candidates, 14 pass height, 13 pass all 49 exact marked cells, five pass all 42 inert tests, and two pass the complete conjunction. The exact negative controls below show why the base rows alone are insufficient. Candidate indices are zero-based, and exponent indices in the inert column are one-based.

| Archived candidate | \(U\bmod2^{32}\) | Distinguishing failure |
|---|---:|---|
| 2 | 309476251 | \(p=7\) divides the differences at exponent indices 1, 3, 5 and 7. Height and all marked cells pass. |
| 5 | 1690580443 | \(\lfloor10^{18}n/H\rfloor=3072499845597977563\), above the upper height. All marked and inert cells pass. |
| 8 | 2796719835 | \(v_{29}(U^2-3^{45220})=2\), with required value 1. Height and the entire inert panel pass. |

The earlier #1912 accepted control was independently reconstructed at tag 174009051, with plus valuation 951, its original five exact rows, and no divisible label at either 956353 or 5301533. The two new witnesses use 28 and 33 proper internal splits of the original 71 coprime whole blocks, respectively. For instance, their first partial selections have gcds 30091 with 18445783 and 1871 with 64570081. Their distinct plus axes and these internal splits place them outside the old 157,440,805,199,872-assignment fixed-plus whole-block exclusion. Wave 193 already replayed that complete join. Wave 278 checked the old literal control and rebuilt the block partition, while leaving the search run to its prior receipt.

## Evidence boundary

The P6 release ZIP was verified at SHA-256 31b1f2e6764dc36ea7f1b47557000b5b22001070ebc30e086d0c318c206afdc8. All 159 outer manifest entries and all 56 nested portable-search manifest entries match. The released raw axes and compact generator are byte-identical to the #2339 blobs. The nested search bytes are authenticated as evidence. The discovery join and its claim of completeness in an extra projected slice were outside this replay, and exactly two positive records among these 20 establishes only that finite-record count.

Historical priorities #367, #356, #693, #765–774 carry forward. The Wave 277 \(s=67\) effective onset and the tighter overlapping #2219 bounds retain their scopes. Literal rank-7 \(C/T\), the H91 tenth witness, and global pointwise representability remain open.

Run python3 -IB verify.py --full for the pinned and independently implemented replays. Add --archive to recheck both ZIP manifest layers against the staged original. No GitHub changes were made. [#2339 immutable certificate](https://github.com/Samsen879/a303656/tree/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses)
