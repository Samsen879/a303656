# Current targeted whole-window onset frontier

Each row bounds the original exception density strictly for every real \(X\ge2^{L\cdot2^{50}}\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). The safe column uses \(K_{42}<2/3\). The physical column uses the separate moment certificate \(K_{42}<277/1000\). Compare onset and cap within each moment column.

| \(L\) | Safe (ppm) | Physical (ppm) | Certificate |
|---:|---:|---:|---:|
| 1234375/17592186044416 | 534178.578502167097 | 534068.352042085318 | #2704 |
| 1953125/17592186044416 | 516158.409832937872 | 516073.153102527455 | #2664 (pinned antecedent) |
| 1234375/8796093022208 | 390237.074019459976 | 390162.281443674266 | #2658 |
| 3246875/17592186044416 | 287432.894434745035 | 287368.832835741250 | #2653 (pinned antecedent) |
| 2265625/8796093022208 | 203858.810181591795 | 203805.795756262130 | #2646 (pinned antecedent) |
| 4578125/17592186044416 | 201406.632677868988 | 201353.924148355917 | #2637 |
| 3078125/8796093022208 | 152272.181617279058 | 152227.649736611621 | #2634 |
| 4564375/8796093022208 | 108749.336011003550 | 108713.694269877228 | #2631 |
| 78125/137438953472 | 101171.328983524011 | 101137.466861830714 | #2625 |
| 384928259/562949953421312 | 87961.927757742130 | 87931.423271211275 | #2623 |
| 104691723/140737488355328 | 81892.391673049866 | 81863.289781211298 | #2614 |
| 127649921/140737488355328 | 75564.593819597235 | 75531.578997952331 | #2597 |
| 523995017/562949953421312 | 73532.908954712705 | 73500.360690373099 | #2591 |
| 251/268435456 | 73289.409317385532 | 73256.942266275122 | #2584 |
| 1/1048576 | 72217.498159058219 | 72185.380436419189 | #2584 |
| 1/524288 | 99210.326245327394 | 99186.009420552719 | #2514 |
| 1/65536 | 15980.622865971853 | 15973.367278804984 | #2509 |
| 1/1024 | 1858.645341872414 | 1857.925381913380 | #2502 |
| 1/256 | 286.711967409575 | 286.385807575439 | #2494 |
| 11/1024 | 246.986385225694 | 246.802315142148 | #2490 |
| 1 | 224.617400530436 | 224.602960745765 | #2487 |
| 2 | 224.426685865578 | 224.416924055231 | #2485 |
| 93 | 224.211827790019 | 224.210709441201 | #2486 |
| 604 | 224.204412266320 | 224.204023823403 | #2481 |
| 1500 | 224.202812592282 | 224.202580241489 | #2478 |
| 1550 | 224.202785922251 | 224.202557792269 | #2478 |
| 1650 | 224.202747241310 | 224.202526961693 | #2478 |
| 1700 | 224.202692724034 | 224.202475985529 | #2478 |
| 2048 | 224.202653674856 | 224.202458042366 | #2465 |

The original loose family remains valid. The \(L=93\) row supersedes its \(128,256,512\) rows in both moment columns, and \(L=604\) supersedes its \(L=1024\) row. The \(L=1,92,603\) calculations concern their respective proof architectures. The pointwise conjecture remains open. [Exact current map](certificates.json) · [Preceding frontier](../sources/wave-315/index/best-onsets.json)

The \(L=1\) onset is earlier, with a looser cap. The former \(L=1\) obstruction retained \(Z\ge3^{31}\), a condition removed by the new marked-tail proof. [Scope and replay](../README.md)

The fractional onsets use the same exponent unit \(2^{50}\). The respective supports, Euler and lattice guards are in the [Wave 318 audit](../README.md). The physical-moment and safe columns are separate.

Wave 320 certifies the earlier asymmetric point \(1/1024\). At \(1/512\), #2498 gives a necessary dual-reservoir lattice ledger without a new cap. The asymmetric \(1/1024\) row already covers that real range at its own looser cap. See the [Wave 320 proof audit](../README.md) for the separation.

Wave 336 adds the three earlier true-floor onsets without replacing the tighter later rows. Both moment requirements and the complete mixed tail are recorded in the [audit](../README.md).

Wave 337 verifies #2658 at the earlier, looser onset. #2653 and #2646 are tighter later comparisons supported by their pinned antecedent receipts. [Audit](../README.md)

Wave 338 improves the same 79-million onset. The pinned #2664 receipt is the next tighter later row. #2672 at 98 million is dominated by #2694 in both columns. #2690 and #2676 are retained as same-onset antecedents. Newer variants outside this wave remain unaudited. [Wave 338 audit](../README.md)

Wave 339 tightens the same 79-million point using the actual unequal mod-8 phases. #2698 and #2694 remain pinned antecedents at that onset. The tighter later comparison rows are preserved. [Wave 339 audit](../README.md)
