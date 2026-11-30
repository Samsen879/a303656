# Exact ternary adaptive correction minimax certificate

For the \(p=3\) code from #1394, the **exact deterministic adaptive minimax cost is nine queries** for correction of one arbitrary bad answer. Adaptivity still helps on clean transcripts. The strategy below stops after six queries on every clean transcript, including the zero transcript. Six is optimal on the zero transcript.

The code is
\[
F(i,y)=a_i+s_i y,\qquad i,y\in\mathbb F_3,\qquad s_0+s_1+s_2=0.
\]
The three intercepts and two independent slopes give \(3^5=243\) words.

## Six-query branch and nine-query fallback

Query \(y=0,1\) for each \(i=0,1,2\). If the sum of the three received differences \(F(i,1)-F(i,0)\) is zero, all six replies are correct. A single changed answer would change that sum by a nonzero amount. Recover the intercepts and slopes and stop.

If the sum is nonzero, query \(y=2\) in all three classes. The nine-node code has distance three. A nonzero word with zero slopes has weight at least three, and a word with a nonzero slope has at least two nonzero slopes, contributing at least four nonzero entries. A class indicator attains weight three. Hence the nine replies identify a unique word within one error. All nine literal nodes satisfy \(i+y\le4\le6\).

Every correct strategy must query each class at least twice on the zero transcript. Otherwise the indicator of a class seen at most once can produce the same transcript with at most one false reply. This gives the sharp six-query lower bound on that path.

## Exact eight-query impossibility certificate

Track candidates in two disjoint sets \(A,B\), according as they have zero or one disagreements with the transcript. For a query and an observed answer, let \(M\) be the set of words giving that answer truthfully. The exact successor is
\[
(A\cap M,\ (B\cap M)\cup(A\setminus M)).
\]
A state with at most one candidate is solved. Otherwise, with \(d\) queries remaining, it is solvable exactly when some query has every successor solvable in \(d-1\) queries.

The replay prunes a state if \((1+2d)|A|+|B|>3^d\). Even in an adaptive tree padded to depth \(d\), a candidate in \(A\) can give \(1+2d\) distinct transcripts, one truthful and two for each possible location of the error. A candidate in \(B\) can give one. Transcripts for different candidates must be disjoint.

I ran the following standard-library certificate. It rules out depth eight **even when queries may repeat**. Every point on the degree-six grid reads one of these nine residue positions, so allowing repeats covers all literal-grid strategies for the lower bound.




The fixed and adaptive worst-case minima are both nine. Their difference is the stopping rule: a fixed correcting design always reads nine nodes, while the adaptive design can certify and return the answer after six.
Run the standalone verifier with `python3 -I -B verify.py`.
