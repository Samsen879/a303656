**Releasing the lifted minus trace produced 14 new literal five-row targets.** All have complete physical profile \(\{73,1181,29,53,5301533\}\), pass all 42 inert checks, and have ordinary height, both heads, and both original integer Gaussian norm certificates. Neither proposed sixth row can be added in the two tested plus-body cosets with the stated 49-factor minus family. The exclusion holds before the prime-square lift.

Two directly replayed examples use opposite signs at 5301533. The plus address consists of the two half-catalog addresses followed by the \(3\)-phase.

| \(U\bmod2^{32}\) | Minus chamber and half-addresses | Plus address | \(U\bmod5301533\) | \(n/H\) interval |
|---:|---:|---:|---:|---:|
| 2766101851 | 1, 8039684, 16908379 | 19792, 14181, 21426 | \(-1\) | \([1.9197,1.9198)\) |
| 315579931 | 2, 25741930, 15860336 | 32368, 137, 2053 | \(+1\) | \([1.0014,1.0015)\) |

Their minus traces modulo \(5301533^2\) are respectively `15574579218496` and `22254150294256`, distinct from each other and from the earlier locked trace `24911995484622`.

### Exact scope and obstruction

I generated two plus catalogs from the literal controls `826224027` and `822513563`. Their source minus traces modulo \(p=5301533\) are \(647746\) and \(4749415\). The order-38 phase filter over **all 29 plus blocks** gives 48 and 87 reciprocal representatives, respectively.

For each retained plus divisor I then admitted **both** row signs. If \(L+R=2\sigma\bmod p\) for the source trace \(L\), the other sign requires \(L-4\sigma\bmod p\). Thus neither the original base trace nor its lift remains fixed on the minus side. The search uses all allocations of the first 49 active minus factors around the winning cut and all four placements of the two large primes.

| Minus trace modulo \(p\) | Plus representatives | Projected pairs passing the heads and four base rows | Ordinary-height pairs | Inert-passing physical five-row targets |
|---:|---:|---:|---:|---:|
| 647746 | 48 | 200 | 179 | 3 |
| 647750 | 48 | 186 | 170 | 5 |
| 4749415 | 87 | 178 | 153 | 3 |
| 4749411 | 51 | 93 | 74 | 0 |
| 4749419 | 36 | 87 | 78 | 3 |

The four indexed base rows are \(73,1181,53,5301533\). Among the **744** projected pairs, **678** pass exactly four base rows and **66** pass exactly five. **Zero pass six**, excluding both requested extensions of the old five-row profile within these families.

The opposite-sign negative control `2751798427` passes \(5501\) and \(5301533\) physically. It reaches five base rows, but label 4 vanishes modulo \(53^2\), and inert 7 fails. This gives an actual additional-row control without counting it as a repair.


### Replay
The complete fixtures are vendored alongside the replay. Run:

```sh
g++ -O3 -std=c++17 release.cpp -o release
python3 -I -B release.py controls
python3 -I -B release.py all
```

The independent direct address controls check two positive targets with opposite signs and one negative (extra row but a prime-square and inert failure). The full replay reconstructs the 744 modular candidates and ordinary heights in the enumerated family.

Fixture hashes:

```
43cb117e4e944f9a4f964e3b0769695ba62bf146a250fad3f0266beb753d52d9  batch.cpp
ff992f0f31527a463d5a54c302dadb8c058e197bf9f0bf71442cf49a2bdc7563  five.py
b005a944339e39d91c59c4ee2e60be20d008fa2ffe07009c7c42ce692ec19b39  joint.py
1001ab68e195979579dc5bf190be99d7f811d5545c37eaa0ea0a7858dcf9126e  q7.py
5025cd8048e52cbb49533010c15b0a5651a8829d650445c90248e631afc30801  six.py
3e93ef3a3ab09bf1a4064f7cc6e3c1ff0161d8e6a66c69cff78f50056b2d4365  six7.py
8bf3552f4623980368266921a73907db15beb37dc328d0d10098886c915f880c  release.cpp
83fe4ba9526a5491dd25afaf00363203831ccc9d7d5fc5daf016d01133112f5b  release.py
```

Root replayed the full census in a clean staging directory; receipt.txt preserves the exact output. Seven previously verified targets use a different physical row (956353), and the prior 5301533 target has tag 465571739, absent from these fourteen. Thus 22 distinct original D=1 five-row targets now have exact verified certificates in these separate batches. No all-six claim.