# Improve the physical window caps at several exact onsets

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This preserves the literal whole-window denominator and original signed/raw scope. It does not prove a pointwise conjecture, and does not send an existing cap to an earlier threshold without recertification.

Both scalers reproduced the $s=61,62,63$ caps. The replay also certifies **224.202660556058 ppm for every real $X\ge 2^{4089\cdot2^{50}}$** under the certified physical $K_{42}<0.277$ bound. This starts earlier than #2418’s $s=62$ result and beats its 224.202660650116 ppm cap by 94,058 ticks. It uses the same full $s=62$ modulus. The tighter cap at $X\ge 2^{2^{62}}$ does not move to this earlier endpoint.

| Onset | Cap with $K_{42}<2/3$, ppm | Cap with $K_{42}<0.277$, ppm |
|---|---:|---:|
| $2^{2^{61}}$ | 224.206925079560 | 224.206775920961 |
| $2^{4089\cdot2^{50}}$ | 224.202763462976 | **224.202660556058** |
| $2^{2^{62}}$ | 224.202762352401 | 224.202659541226 |
| $2^{2^{63}}$ | 224.202339849087 | 224.202269209584 |

All caps are strict and use $\lfloor2X\rfloor-\lfloor X\rfloor$. At the earlier endpoint the two scalers use the same exact integer $\ell=4089\cdot2^{50}$, replacing $2^{62}$ in both the logarithmic and AP guards. The full-modulus lattice slack exceeds $5{,}571{,}423{,}825{,}228{,}818$ using $0.694$ for the upper bound on $\log 2$. The next tested point, $\ell=4088\cdot2^{50}$, passes the lattice guard but gives 224.202660701272 ppm. The older cap fails at that point in this replay. [Captured two-scaler wrapper](/workspace/scratch/dc076fb1d8af/a303656-codex-audit/updates/wave-295/sources/window.py) · [#2418 baseline](/workspace/scratch/dc076fb1d8af/a303656-codex-audit/updates/wave-295/README.md)

### What the $s=61$ gap requires

The $s=62$ modulus itself cannot be carried to $2^{2^{61}}$ through the existing lattice transfer. Its $q_Z$ component alone, with $Z=2^{60}$, satisfies $\log q_Z\ge\theta(Z)>0.9999Z$, while $\log\sqrt X=(\log 2)Z$ at that endpoint. This obstruction survives any overlap between the two order reservoirs. The $s=61$ replay uses the separate, feasible $Z=2^{59}$ modulus. [Frozen full-modulus and prime-envelope hypotheses](/workspace/scratch/dc076fb1d8af/a303656-codex-audit/updates/wave-292/README.md)

At that feasible point, the tight $s=62$ cap allows **1,074,534,816** payment ticks. The fixed rows other than high raw-square and signed cost total just under **218,423,855** ticks. Keeping the full high-raw formula, I bisected the omitted-tail input with the directed square roots from the scaler. The table gives the largest payable input, in units of $10^{-24}$, for each proposed one-sided signed ceiling.

| Signed ceiling, ticks | Largest payable omitted-tail input |
|---:|---:|
| 0 | 5,403,984,513 |
| 250,000,000 | 3,338,632,863 |
| 500,000,000 | 1,339,425,623 |
| 750,000,000 | Fails with zero omitted tail |

The current inputs are 998,974,343 signed ticks and $32,251,083,228$ omitted-tail units. Thus merely proving a nonpositive signed term still requires a sixfold reduction in the payable omitted-tail input, unless the raw-square formula itself is sharpened.

There is an exact way to target that raw payment while keeping the signed test. On the literal window write $Y$ for the Gaussian count, $H$ for the reference profile, $a$ for the original adaptive inverse threshold, $g=(1-aH)_+$, and $u=a(Y-H)$. With $\phi(y)=(1-ay)_+^2$, the exact pointwise remainder is
$
\phi(Y)=g^2-2gu+\mathcal B,\qquad
\mathcal B=
\begin{cases}
u^2-(u-g)_+^2,&aH\le1,\\
(u_--(aH-1))_+^2,&aH>1.
\end{cases}
$
Here $Y\ge0$ implies $u_-\le aH$, so on $aH\ge\gamma\ge1$ we have $\mathcal B\le u^2/\gamma^2$. This retains the original $-2gu$ pointwise. It gives the following concrete sufficient pair of estimates on the **same physical window**, with averages divided by the actual integer denominator:
$
-2\langle gu\rangle_X\le 500{,}000{,}000\cdot10^{-18},\qquad
\left\langle u^2\mathbf1_{aH<4}\right\rangle_X
    \le329{,}684{,}179\cdot10^{-18}.
$
Indeed, the four raw rows together give $4,188,249,934$ ticks before the separate endpoint allowance. The new raw payment is at most
$
\frac{4{,}188{,}249{,}934+15\cdot329{,}684{,}179}{16}
<570{,}844{,}539.
$
Adding the signed ceiling, the unchanged 3,690,276 head ticks, and the single AP/endpoint tick clears the target. The two global reserve ticks stay in their original places. This criterion uses the full raw residual and adds no separate omitted-tail refund. The arithmetic estimates it requires remain open, so **the tight $s=62$ cap is still unproved at $s=61$**.

### Inline replay

Run with `python3 -IB patch.py [updates-directory]`. It reads the captured sources, verifies the wrapper hash, and applies the patch in memory. The source checks its own posterior and scaler hashes. Only the signed cumulative-tail function and the explicitly tested onset inputs change.

The terminal knapsack costs below are exact integers from $\lfloor32\log_2 n\rfloor=(n^{32}).\mathrm{bit\_length}()-1$, in the order $((Z-1)//2,H_3,H_5)$. The retained-factor numerators are outward ceilings at scale $10^{12}$.

| $s$ | Terminal costs | Terminal factor numerators |
|---:|---|---|
| 61 | $1855,943,888$ | $802102096680,798423334454,798285436894$ |
| 62 | $1887,960,904$ | $802131219569,798423334454,798364172054$ |
| 63 | $1925,966,637$ | $802315982894,798423334454,797075124460$ |

In particular, $H_3=35000^2=1{,}225{,}000{,}000$ costs **966**, whereas $H_3=2^{30}=1{,}073{,}741{,}824$ costs **960**. The rounded factors happen to agree. The code computes each cost from its own reservoir and takes the maximum of the three valid factors.


Dependencies: #2418, #2447, and the immutable [Wave 295 sources](https://github.com/Samsen879/a303656/tree/b754e803649e66853b1575b303769a31a875fd7d/analysis/research-index/wave-295) with the sibling Wave 292 family source. Root `python3 -I -B groups.py` rebuilds all exact group costs; `python3 -I -B replay.py PATH_TO_audit_updates` evaluates both physical scalers at each listed onset, with SHA pins. The strictly tighter cap at s=62 remains limited to its own original onset.
