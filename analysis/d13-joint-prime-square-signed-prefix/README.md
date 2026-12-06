# Exact joint native prime-square gates by signed sorted prefixes

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is a reusable bounded join and exact D=13 partial-row controls, not a third seven-row witness or a general exclusion. Scope: the literal menu and both original Gaussian outputs in the proof.

The joint $29^2,1181^2$ gate can be counted with **100 sorted-prefix probes per minus record**, independent of the size of the rare marker. I verified it on a disjoint slice of the second #2339 origin, moving $73$ from $a$ to $b$ and $5301533$ from $b$ to $a$ before the free exchanges.

The signed-prefix join and direct square-level replay agreed on all **1,078 height-valid addresses**. I reconstructed both signed Gaussian outputs and checked both heads, all 49 valuation cells, and all 42 inert conditions on each. There were **316 inert survivors**, with 289 having two exact rows and 27 having three. One physical control is `1363347227` at $(k,\ell)=(22610,21279)$, with rows $1181,29,53$.

### Exact joint gate

Put $N=M+R=26U$, where $M=169a^2+b^2$ and $R=169d^2+t^2$. For either prime $p\in\{29,1181\}$, the marked exponents satisfy $3^{E_i}\equiv1\bmod p$ and the other exponents give different residues. The exact row therefore has two base targets for $N\bmod p$, namely $\pm26$, and eight forbidden lifts for $N\bmod p^2$:
$
\mathcal B_p=\{\pm26\cdot3^{E_i/2}\bmod p^2:\ i\text{ marked in row }p\}.
$
I also checked this equivalent test against the literal valuation tests at all 841 residues for 29 and all 1,394,761 residues for 1181.

Use four plus indexes, with moduli $(29^{1+i},1181^{1+j})$ for $i,j\in\{0,1\}$. Each bucket includes the signed orientation address $d\bmod13$ and is sorted by $R$. Probe the base targets when the index is 0 and the forbidden lifts when it is 1. In each bucket take the prefix $R\le26V-M$. The exact count is
$
C_{00}-C_{01}-C_{10}+C_{11}.
$
The four terms require $4+16+16+64=100$ probes, compared with 117,700 target pairs if both sets of allowed square residues are expanded.

| Cut | Both base rows | Bad at $1181^2$ | Bad at $29^2$ | Bad at both | Both exact rows |
|---|---:|---:|---:|---:|---:|
| Before joint height | 1,584 | 8 | 234 | 2 | 1,344 |
| At ordinary height | 1,273 | 6 | 191 | 2 | 1,078 |

The overlap correction matters on the actual slice. A separate physical control, `1922948251`, passes row 29, orientation, both heads, height, and both signed identities, but the marked cell $i=2$ vanishes at $1181^2$. Its inert replay also fails at $(23,3)$.

The bounded menu fixes $k=22610$, uses minus shapes $(1,2),(2,1),(1,3),(3,1)$ and plus shapes $(1,2),(2,1)$, and moves capacity-one pieces only. The exact independent bands leave 58,308 minus records, of which 14,544 pass the dyadic head. They leave 3,759 interior plus phases. The 3-head is automatic on these endpoint–interior pairs. Orientation permits at most one of a plus core’s two adjacent phases.


## Replay

Run `python3 -I -B replay.py PATH_TO_STOCK`, where PATH_TO_STOCK has the four stock files at the exact [#2419 source head](https://github.com/Samsen879/a303656/tree/2cc1980add95679100dfc0a3614327819163ec14/analysis/d13-height-unique-phase-asymmetric-controls). The script verifies the four original SHA-256 hashes before any calculation. Root independently replayed the entire menu and enumerated all 841 and 1,394,761 scalar residues at the two moduli, finding 50 and 2,354 valid residues respectively, with eight forbidden lifts in each case. Dependencies: #1912, #2339, #2419, #2428.
