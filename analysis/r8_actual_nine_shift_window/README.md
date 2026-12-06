# The actual nine-shift window tripling bound first fails at length 67

Let B be the set of nonnegative integers that are sums of two squares. The full exponent box $0\le c,d\le2$ gives shifts $S=\{2,4,6,8,10,14,26,28,34\}$. For integers $x\ge34$ and $H\ge1$, put

$$
I=[x+1,x+H],\qquad J=[x+1-\min S,x+H-\max S],
$$

using the empty set when the endpoints of $J$ are reversed. Define the inner-source count $B_{\rm in}=|B\cap J|$ and the actual target count $U=|(B+S)\cap I|$. The proposed bound $U\ge3B_{\rm in}$ fails for the shortest possible length $H=67$.

| x | H | all possible sources | inner true sources | actual targets |
|---:|---:|---:|---:|---:|
| 6151989838943952001 | 67 | 99 | 11 | 32 |
| 728124478262287756417 | 73 | 105 | 13 | 35 |

The source hull is every integer from $x+1-\max S$ through $x+H-\min S$, including all boundary sources outside $J$. Every source is classified using either explicit square coordinates or a coprime factor block $d\equiv3\pmod4$. The latter proves an inert prime with an odd valuation irrespective of whether $d$ is prime. The supplied windows include one and three extra boundary sources, respectively; their shifts are included. The replay rebuilds the target count and verifies a full-exponent-box representation for every one of the 73 integers in the second window. These are not counterexamples to A303656.

## Universal positive bound through H = 66

Every inner source can use every shift in $I$; add the lower bounds for the even and odd sources, whose targets have disjoint parity.

* If the source is even, dividing it by 2 preserves the sum-of-two-squares property in both directions. The normalized even-source interval contains at most 17 consecutive positions since $J$ has at most 34 integers. Embed it in a full 17-position model. For each of the 16 possible phases, build a matching for all normalized sources locally allowed modulo 16, taking three distinct shifts per input with no collisions overall. The replay regenerates the matchings using elementary augmenting paths and ordinary integer target positions. A matching for the full model restricts to any actual subset.
* An odd norm is 1 modulo 4 and cannot be 3 or 6 modulo 9. There are seven such residues modulo 36, so $J$ contains at most seven odd norm sources. The shifts form two disjoint classes modulo 4 of sizes 3 and 6. A nonempty set of $n$ sources has at least $(n+2)+(n+5)\ge3n$ targets, by $|X+Y|\ge |X|+|Y|-1$ for finite nonempty subsets of the integers.

The earlier arbitrary source-set Hall inequalities from #172 are distinct and remain valid.

## Reproduction

Run `python3 replay.py` (standard library). A JSON source row is `[offset, u, v]` and the source is base plus offset. $u\ge0$ encodes square coordinates; $u<0$ encodes obstruction divisor $-u$ and cofactor $v$. Arithmetic precision beyond 64 bits is needed.
