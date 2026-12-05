# Wave 3 R2: A2 and the exact ACP converse gap

**ACCEPT WITH SOURCE CORRECTION:** A2 is a statement about the zero set of the eventual law's Haar density, not a proof of full support. **UNJUSTIFIED:** the frozen handoff's unrestricted one-class reverse for native bases \((3,5)\).

## A2

For \(\rho=F H\) on \(\widehat{\mathbb Z}\), where \(H\) is Haar probability, put \(F_q(a)=q\rho(a+q\widehat{\mathbb Z})\). The union of finite zero cylinders is the pointwise complement of \(\operatorname{supp}\rho\). Identification with \(\{F=0\}\) is only modulo Haar null sets. The forward inclusion holds by vanishing average on each cylinder. For the other direction, reveal complete low-prime target coordinates, and put \(L_P=E(F\mid\mathcal F_P)\). The uniform rough-conductor estimate in [A2](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf) is
\[
\sup_{P\ge5}\sum_{(d,\prod_{\ell\le P}\ell)=1}
     (d\,r_P(\operatorname{ord}_d 5))^{-1}<\infty,\qquad
r_P(v)=\prod_{\ell>P}\ell^{v_\ell(v)}.
\]
Condition on the low *exponent* coordinates first. Parseval and the local norm-noise factors give a uniformly \(L^2\)-bounded high-target density for each compatible low exponent label. Mix those high densities using the nonnegative low-output likelihood divided by \(L_P\). Jensen gives \(E(F^2\mid\mathcal F_P)\le C L_P^2\). On \(L_P>0\), Cauchy–Schwarz gives \(E(1_{\{F>0\}}\mid\mathcal F_P)\ge1/C\); the left side tends to the indicator almost surely. Thus almost every point with \(F=0\) has some \(L_P=0\). Proposition 13 provides the separate finite-precision step: after tame periods are fixed, integrals of the remaining independent primary digits yield locally constant low marginals. Consequently those zeros already occur on finite zero cylinders. This proves POS iff LP, regardless of the unresolved status of LP.

Cite [Pomerance–Shparlinski](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7), printed p. 344 for base 2 and p. 346 for the fixed-base extension. The published lower smoothness endpoint is \(\exp\sqrt{\log x\,\log\log x}\). The [frozen correction](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L54) repairs the supporting shell endpoint, treats bounded \(u\), and uses a narrower sufficient large-\(x\) range. None of this gives a pointwise statement about an arbitrary version of \(F\).

## One fixed odd target vector

Let \(m\) be a product of powers of inert primes \(p>3\), \(y\bmod m\) be fixed, \(h=v_3(\operatorname{ord}_m25)\) (empty order one), and \(W_{ij}\) be the beta half-exponent residues mod \(3^h\) with at least one common odd-prime survivor for \(\alpha\equiv i,\beta\equiv j\bmod2\). Each residue compatible with the odd data leaves a beta variable \(\beta=j+2(v_0+Nt)\), \(N=\operatorname{ord}_m25\) odd. The valuations of \(25^N-1\) at 2 and 3 are respectively 3 and \(h+1\). Thus the **same** \(t\) runs independently over all compatible high 2- and 3-primary digits by CRT. Averaging the norm counts over those lifts gives literal value cutoffs \(3,h+1\). For support, when \(h\) is even, dropping the last ternary digit is valid because an exact \(3^h\) shell has even valuation and a zero residue passes; the resulting support caps are \(3,2\lceil h/2\rceil\).

Every dyadic target preserves a whole alpha row; residues 3 or 1 mod 4 can select precisely row 0 or 1. A single ternary unit target of beta parity \(b\) never kills the other beta parity and can kill a whole matching label exactly when its difference from the one center \(L\bmod3^h\) has even valuation strictly below \(h\) (the residual valuation is one larger). Thus for freely selectable small targets the exact criterion is one row with \(W_{i,1-b}=\varnothing\) and \(W_{ib}\subseteq\{t\ne L:\ v_3(t-L)\text{ even}\}\). At \(h=0\) the mask is empty. Prescribing either prefix instead requires the single compatible center to cover the matched-label union over **all** retained dyadic classes, with no survivors in the unmatched classes.

In a common native tame cell, primes with positive base-5 character see identical beta-mate powers. A negative-sign prime can threaten at most one mate because the two residuals differ by twice a unit. Fresh primary choices at different primes can be bundled; if each mate can survive somewhere in the cell, there is one raw refinement on which both survive. This does not imply sibling collapse from an ordinary one-class cover. A real zero needs actual \(p^k\) violations for all retained exponent pairs with one shared odd target vector. The [producer](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L32-L59) proves a finite zero forces a covered class and establishes a compatible two-class sufficient condition in the pretend model. The [one-class converse in the handoff](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/docs/ALMOST_ALL_ROUTE_HANDOFF.md#L23) is not proved by that reasoning. No counterexample to the native unrestricted statement is claimed.

## FINITE COMPUTATION: critical native control

```python
def res(p, y, beta):
    q = p*p
    return (y-pow(3,6,q)-pow(5,beta,q))%q
assert res(7,9,15+903)==7
assert res(43,49,15)==1634
assert 267%21==15%21
assert (res(7,9,267),res(43,49,267))==(23,0)
```

The failure of both mates at one choice does not kill their whole tame cell. See card for exact recorded wall time and remaining gaps.
