# Exact native two-center cross-phase geometry at 4297

**The two-center pairing extends exactly to admissible phase pairs separated by \(169\) modulo \(4297\).** The pair \(418\leftrightarrow587\) is an isolated edge of that relation. It also has a second center choice that reduces the exact clipped phase-587 fringe from **1,332 to 935**. This is optimal among two reflections from phase 418 with the original CRT locks.

### Why the phase difference is forced

Write \(q=4297\), \(K=2512\), \(V=1711\), \(\rho=V/K=2233\), and \(d=-4VK=169\) in \(\mathbf F_q\). The phase is \(\tau=(V/u-Ku)^2\). A four-element fibre has the form \(\{\pm a,\pm b\}\) with \(ab=\rho\). Its two partitions into non-antipodal pairs have squared chord lengths, after scaling by \(K^2\), equal to \(\tau\) and \(\tau-d\).

The partition into antipodal pairs has distinct chord lengths up to sign. A reflection keeps chord length, so that partition can match only another antipodal partition, in which case the two fibres coincide. Thus a disjoint two-pair match between distinct fibres requires a common value in \(\{\tau,\tau-d\}\) and \(\{\tau',\tau'-d\}\). This forces \(\tau'-\tau=\pm d\).

Conversely, take \(\tau'=\tau+d\) and choose \(x,y,z\) with
\[
 (Kx)^2=\tau,\qquad (Ky)^2=\tau-d,\qquad (Kz)^2=\tau+d.
\]
The source pairs are \(\pm\{(y+x)/2,(y-x)/2\}\), and the target pairs are \(\pm\{(z+x)/2,(z-x)/2\}\). The two possible full pairings use the opposite centers \(\pm(y+z)/2\) or \(\pm(y-z)/2\).

Under the native caps, a phase is admissible exactly when \(\tau,\tau-d,69-\tau\) are nonzero squares. The lower cap is \(169-\tau=-(\tau-d)\), and \(-1\) is a square. The degenerate phases \(0,169\) fail the upper and lower caps respectively. Hence the allowed pairs \(\tau\to\tau+d\) have a five-character test on
\[
\tau-d,\quad \tau,\quad \tau+d,\quad 69-\tau,\quad 69-\tau-d.
\]
Each phase has at most two partners. The neighboring phases \(249\) and \(756\) fail the test for admissibility, which isolates \(418\leftrightarrow587\).

For completeness, three hits cannot furnish a different two-center plan. A three-hit source has the form \(a,-a,b\). For distinct fibres and a nonzero center \(h\), the antipodal pair in the target must come from \(a,b\) after choosing the sign of \(a\). Then \(h=(a+b)/2\), and the target requires \((b-a)(3a+b)=\pm4ab\). The equation for \(b/a\) either gives a degenerate or same-fibre case, or gives \(3h^4=4\rho^2\). Its four roots are \(\pm319,\pm1706\). The only resulting phase pairs are \(\{1563,1732\}\) and \(\{2734,2903\}\), whose respective upper caps fail at \(1732\) and \(2903\).

### Exact native clipping

For \(418\to587\), the normalized roots \(x,y,z\) can be taken as \(3998,1723,854\). The two center choices are \(\{\pm860\}\) and \(\{\pm2583\}\). The table counts unpaired **target** factors for the nearest center lift on each side of \(L+U\), using the original \(D,53^3,47\) locks.

| Center mod \(4297\) | Target labels | Lift below \(L+U\) | Lift above \(L+U\) |
|---:|---|---:|---:|
| \(860\) | \(1572,1871\) | 936 | 739 |
| \(-860\) | \(2426,2725\) | 593 | 1,045 |
| \(2583\) | \(1572,1871\) | **397** | 1,246 |
| \(-2583\) | \(2426,2725\) | 1,132 | **538** |

Farther lifts on the same side only shrink the paired clip. The minimizing centers are \(623738835560756835920194\) and \(623738840385947478717922\). Both are units modulo the original owner-31 stock. The new count uses only CRT floor quotients. The original phase-587 stock certificate remains the one already replayed.

## Offline replay

`python3 -I -B verify.py` reproduces the exact floor-quotient counts from the original reduced parameters. The paired product certificate for 587 is [#3500](https://github.com/Samsen879/a303656/pull/3500); its independently authenticated inputs fix the physical bounds and owner stock used here. For the original factor and phase conventions, see [#3489](https://github.com/Samsen879/a303656/pull/3489). This result changes the optimal pairing geometry but does not close another stock case.
