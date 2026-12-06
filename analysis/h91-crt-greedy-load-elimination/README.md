# Exact greedy decision procedure for ordered CRT positivity certificates

**Yes, for the ordered-load criterion in #1425.** Greedily eliminating any variable whose maximum conditional load is below one preserves the existence of a valid order. Here elimination means taking the bucket’s lower bound and deleting its factors. If elimination instead inserts an exact contraction message, the greedy statement is false, even for hard CRT cylinders.

## Exact order finder

For a set \(U\) of remaining variables, keep the original factors whose scopes are contained in \(U\). For \(v\in U\), define
\[
L_U(v)=\max_{x_{U\setminus\{v\}}}
\mathbb E_{x_v}\sum_{\substack{i:\ v\in S_i\\S_i\subseteq U}}(1-f_i).
\]
Remove any \(v\) with \(L_U(v)<1\), record the multiplier \(1-L_U(v)\), and delete its incident factors. The reverse of the removal order is the variable order for #1425.

The key inequality is \(L_{U'}(v)\le L_U(v)\) for \(v\in U'\subseteq U\). Passing to \(U'\) deletes nonnegative summands, and any retained conditioning assignment can be extended to \(U\). Thus a valid removal order on \(U\) restricts to a valid order on every subset. In particular, any eligible first choice preserves feasibility.

This gives an exact structural certificate. The algorithm stops early precisely when there is a nonempty subset \(C\) with \(L_C(v)\ge1\) at every \(v\in C\). No variable of \(C\) can be the first removed from \(C\). Such subsets are closed under union by the same monotonicity, so the residual set is the unique largest one, independent of tie choices. A failure certificate consists of that set and one conditioning assignment witnessing load at least one for each of its variables. It certifies failure of the **ordered-load criterion**. For instance, on \(\mathbb Z/2\times\mathbb Z/3\), forbid each cell with \(x=0\) or \(y=0\) as its own cylinder. Both loads are one, yet the surviving density is \(1/3\).

With incidence lists, eligibility needs at most \(n+\sum_i(|S_i|-1)\) exact load computations if each deleted factor triggers an update only at its remaining variables. Dense maximization can enumerate the product of the neighboring domains. Single-prefix separators admit the sparse maximum calculation from #1425. For arbitrary sparse CRT cylinders, even **one** load maximization can encode 3-colourability. Use a binary pivot and a distinct odd-prime variable per vertex, with \(0,1,2\) as the designated colors. For each edge and each of its six proper color pairs, add loss \(2/m\) on the cylinder fixing that pair and pivot zero, where \(m\ge2\) is the number of edges. The conditional load is the fraction of edges correctly colored using designated colors. Its maximum reaches one exactly when the graph is 3-colourable. This complexity observation concerns general cylinder inputs.

## Native and exact-contraction checks

On the frozen \(37/37^2\) component, all three variables are eligible initially. In the order \(37^2,149,191\), their initial loads are
\[
\frac{11150038613591}{200858754747660},\qquad
\frac{11027}{1643172},\qquad
\frac{42403}{8099164}.
\]
For the first maximum, each shallow factor can activate at most one prefix at a fixed private residue, because its two private root residues are distinct. The two private residues can be chosen independently, and the deep factor contributes both of its \(37^2\) addresses. I replayed the frozen orbits and checked these maxima. [Frozen Pell evaluator](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

For the exact-message distinction, take \(x\bmod3,y\bmod5\) and three hard passing factors. The unary factors forbid \(x=0\) and \(y\in\{0,1\}\). The joint factor forbids \((1,2),(1,3),(2,0),(2,1)\). The initial loads are \(2/3\) at \(x\) and \(4/5\) at \(y\). Contracting \(x\) exactly leaves load \(1\) at \(y\), so the strict load test stalls. Contracting \(y\) first leaves load \(13/15\) at \(x\), so that order succeeds. The exact passing density is \(4/15\).




The deletion algorithm decides whether a valid ordered-load certificate exists. The density bound can depend on the chosen order.
Replay shows exact-message elimination must not be substituted for deletion in the theorem.
