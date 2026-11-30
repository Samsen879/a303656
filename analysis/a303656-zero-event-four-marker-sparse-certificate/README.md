# Sparse four-marker inverse-moment certificate

This certificate verifies one actual frozen seed directly. It improves the certified deficit on seed 566731091, phase (0,5), from 2303407756 to 2334244403 at scale 10^15; exact gain has lower endpoint 30836647 at the same scale. No four-marker global claim. Full proof and controls below.

四标记位移沿用 \(+\) 两两、\(-\) 三重、\(+\) 四重的容斥。每个负三重项有一个不同的两两归属，逐格满足 \(H_{\rm pair}-H_{\rm triple}\ge0\)。背景加上全部位移是四个命中集合的补集质量，非负。对 \(z_+^2,z_+^3\) 分开加入这些非负位移，凸性保证增量和是下界。内核的负三重修正恰好把相应位移从 \(H_{\rm pair}\) 改为 \(H_{\rm pair}-H_{\rm triple}\)。


## Matching extension and limitation

同一归属机制还适用于五标记。把每层负的奇数阶子集注入其正的偶数阶直接子集。秩 \(r\) 的左度为 \(r\)，右度为 \(k-r+1\)。当 \(r\ge k-r+1\) 时，数边即给 Hall 条件。四、五标记的所有负层都满足该条件。六标记时三重项有 20 个、两两项只有 15 个；若同一正质量活格命中全部六个目标，每个三重项与其可用两两项质量相同，每个两两项只能承接一次。这是“一负项配一真子集”的严格障碍。

## Reproduce

Run `python -I -B four.py verify.py`. The included `verify.py` is exactly pinned to #1448 at d8adafa748d368c556ddb663352ce7aed445d052, SHA-256 `3fa764cc8710c43b8e20b733b1c578599d630751ae987e0e18a3d5f8685551c5`. Expected last line `9105 2334244403 30836647`. Root reproduced successfully. The best full 216-slice result in #1454 uses three markers, not this local four-marker certificate.
