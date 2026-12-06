# Exact adaptive correction with multiple errors

For the mixed-radius code \(F(i,y)=a_i+(b+ci)y\) over \(\mathbb F_p\), the exact deterministic adaptive cost of correcting up to \(e\) arbitrary bad answers is
\[
\boxed{p(e+1)+e}
\]
in the worst case, and \(p(e+1)\) on the zero transcript. This holds for every \(e\ge2\) and prime \(p\ge2e+1\), including the requested range \(p\ge2e+3\). The strategy uses distinct nodes on the literal degree-\(2p\) grid. For comparison, the fixed correcting design requires \(p(2e+1)\) nodes in this range.

## Upper bound

First query \(y=0,\ldots,e\) in each class \(i=0,\ldots,p-1\). Fit a word to the replies with at most \(e\) disagreements. The slope vector of any such fit is unique. Two distinct affine slope vectors differ in at least \(p-1\) classes. In each differing class, two affine lines can agree at at most one of the \(e+1\) queried ordinates, whatever their intercepts. Therefore any two words with different slopes have first-stage distance at least \(e(p-1)>2e\).

Subtract the recovered slopes from all first-stage replies. Let \(L_i\) be the minimum number of disagreements in class \(i\) with a constant intercept, and put \(L=\sum_i L_i\). The most frequent intercept in class \(i\) occurs \(e+1-L_i\) times. Any other intercept occurs at most \(L_i\) times, so it costs at least \(e+1-2L_i\) additional disagreements. A class can remain ambiguous only if
\[
e+1-2L_i\le e-L,
\qquad\text{equivalently}\qquad 2L_i\ge L+1.
\]
At most one class can satisfy this inequality.

If a class \(j\) is ambiguous, all other intercepts are already determined. The remaining error budget for class \(j\), including its first-stage replies, is \(E=e-\sum_{i\ne j}L_i\). Continue querying that class until only one intercept is compatible. By \(2E+1\) total replies there, two different constants cannot both explain the replies within \(E\) errors. This costs at most \(e\) additional queries. The largest ordinate used is at most \(2e<p\), and \(i+y\le p-1+2e\le2p\).

The same decoder works for the full #1397 module modulo \(p^{p-1}\). Fit the slopes in its order-\(p\) subgroup, then use the same intercept counts over the full answer ring. The corrected intercept values at \(i=0,\ldots,p-1\) determine the intercept polynomial by unit Vandermonde interpolation.

## Matching adversary

On the all-zero transcript, each class must be queried at least \(e+1\) times. Otherwise its indicator word could give the same transcript by spending at most \(e\) lies.

Follow the zero transcript to the first query at which every class would have been visited at least \(e+1\) times. This is query \(T\ge p(e+1)\). Let \(j\) be the last class to reach that threshold. At query \(T\), reply \(1\), then keep replying \(1\) in class \(j\) and \(0\) elsewhere. Until the \((e+1)\)-st such reply in class \(j\), the transcript is compatible with both the zero word, which spends at most \(e\) lies on the ones, and the class indicator, which spends exactly \(e\) lies on the earlier zeros in that class. Thus at least \(e\) more queries after \(T\) are required. This lower bound also allows repeated queries. For the full module, use \(p^{p-2}\) in place of \(1\).

## Reproducible two-error case

I ran all chronological error patterns of weight at most two for \(p=5\), including errors during follow-up queries. The decoder used 15, 16, and 17 queries in 1,465, 660, and 120 patterns respectively. Patterns assigned to unused slots are counted separately. One truth suffices for this check because adding a codeword translates the fits and preserves the query decisions.


Run `python3 -I -B verify.py` to replay every weight-at-most-two chronological pattern at p=5. Includes errors during the final adaptive queries. Extension of #1399; no native chart claim.
