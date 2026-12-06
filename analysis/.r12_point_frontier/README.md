**The integer bound closes the five-point gap and improves the bound on a full three-slice native window.** The larger window has 22 literal guard survivors and six active residual rows. Its exact integer coverage cap is **169**, against a certified fractional optimum of **171**, out of total weight 317. It therefore certifies at least **148** surviving weight at that prescribed target.


### Integer cut and exact algorithm

**Rectangle cut.** If four points occupy a \(2\times2\) grid of distinct labels for two rows, one label choice per row covers at most three of the four. Selecting a row and a column leaves the opposite corner. Thus \(\sum_{i\in T}z_i\le3\) on those four points for the two-row problem. More generally, an exact integer cap for a subset of rows on \(T\) gives a valid cut after adding the outside rows’ charges on \(T\).

On the native five-point fixture, the fractional optimum \(17/2\) covers all four grid points fractionally to one. The rectangle cut, with weights \((2,2,2,2,1)\), gives \(2\cdot3+1=7\), attained by an integral label selection. The exposed \(v_{53}=1\) at the fifth point still produces no admissible mask for the reader modulo \(53^2\).

**Point-frontier algorithm.** For an order of the residual rows, let \(S_i\) be the points read by at least one row on each side of the cut after row \(i\). A state \(C\subseteq S_i\) records the points already covered there. Its value is the greatest weight already credited by any prefix selection with that state. Choosing mask \(A\) in the next row gives
\[
 C'=(C\cup A)\cap S_{i+1},
 \qquad \text{new value}=\text{old value}+w(A\setminus C).
\]
Every previously covered point that can occur in \(A\) lies in \(S_i\). The state therefore contains all information needed by the suffix. Taking the maximum for each new state proves the recurrence by induction.

For each row, retain its label masks on \(S_i\cup S_{i+1}\) and the weight private to that row. The disjoint label partition means that only empty boundary signatures can coincide. Keep their greatest private weight. For a fixed order, the transition count is at most \(\sum_i 2^{|S_{i-1}|}k_i\), where \(k_i\) is the number of retained options. The replay separately minimizes the maximum frontier width by a subset recurrence over the row order.

### Full native three-slice test

The fixed target is
\[
N_3=55511151231259980715144679934730566837.
\]
The activated limits in the retained late domain are \(x\le39,39,25\) at \(y=1,2,3\), respectively. There is no activated \(y\ge4\). The replay checks both literal 5/29 guards and forms the complete window from the inherited panel. Of the eight exposed residual primes, 61 and 89 each have only product valuation one. Their squared readers admit only the empty mask. The remaining rows are \(71,1951,23,67,179,1223\).

| Test | Exact outcome |
|---|---:|
| Original integer weights | Integer cap \(42\), fractional optimum \(85/2\) |
| Reweighting \(4w+\mathbf e_3\), with zero-based index 3 | Integer cap \(169\), fractional optimum \(171\) |
| Minimum frontier width | 16 |
| Peak states and transitions in the replay | 582 states, 8,376 transitions |
| Independent Cartesian oracle | 368,640 selections, same cap |
| Actual full-panel survivors | 12 points of total reweighted mass 160 |

The reweighting adds one unit at \((25,1)\), which both the displayed integer witness and the fractional optimum cover. It yields a gap of two with integer weights of gcd one.

An eight-point rank cut of 6 rejects the displayed fractional solution, which has mass \(13/2\) on those points. A second exact fractional solution satisfies the cut at equality and still attains 171. A weighted core cut does close the bound: condition on rows 71 and 23, then maximize the two singleton slots of rows 179 and 1223 on their disjoint supports. That gives **133** on the first two slices. The disjoint third-slice rows contribute at most **36**.

At this same target, \((8,1)\) passes the panel and has true square coordinates \((4110546645937176500,6214061272858082243)\). The panel survivor \((8,3)\) instead has \(v_{22123}=1\), with \(22123\equiv3\pmod4\) prime and outside the panel. The cap 169 is the integer optimum of the complete-label relaxation with fixed valuation budgets. It bounds hits in this prescribed window; it gives no uniform height guarantee for other targets.


Assemble [#371](https://github.com/Samsen879/a303656/pull/371) and its pinned dependencies, place frontier80.py with those sources, then run `python3 -B frontier80.py`.
