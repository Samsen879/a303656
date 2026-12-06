# Eight-slope near-root scan on the protected H91 Pell orbit

The finite set is primitive rational slopes (A,C)/B with B≤4096, A≥5B, C≥0 and 25B²≤A²+C²≤50B². The square leading coefficient reduces the search to 2,818 packets. The inert, W, mod-3, and mod-7 screens respectively reject 1572, 1227, 6, and 5 packets, leaving exactly eight within this window.

The verified p=2297 control has (A,C,L)=(12768,1710,624880056). Its protected actual packet matches the rational residual through p⁴ and selected finite congruences. An adjacent carry first differs at p⁴ (the rational residue is taken by inverting its unit denominator, not by taking an ordinary remainder). Neither provides a new integer square.

Run `python3 -I -B check.py`; it also checks nine known integer positives, 47 coprime negative blocks and the e=73 boundary. This does not exclude larger denominators or settle the original H91 tenth row.
