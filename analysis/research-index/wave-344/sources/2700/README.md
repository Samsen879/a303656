# Offline proof and replay
 
Restore the exact binary parent using the pinned manifest and unpacker from #2691 at https://github.com/Samsen879/a303656/tree/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure . Root built independently and matched every original signed interval and complete per-lane receipt.

See PROOF.md for exact formulas, scope, counts and the portable proof.
On LP64 with Python 3.10+, C++17 and GMP headers:

    sha256sum -c SHA256SUMS
    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 paired_crt_wide_product.cpp -lgmpxx -lgmp -o dual
    python3 verify_qp3_intervals.py D13_fixed_U_mixed_q_order_caps.zip ./legacy ./dual --expect qp3_interval_receipts.json

Use --jobs 1 for serial execution. Leave Python assertions enabled.
The caps archive carries the literal setup and the preceding
prime-floor and high-phase proof. This verifier pins those inputs,
reruns the actual witnesses and negative controls, and certifies
every new line and finite interval. --expect compares the complete
newly constructed receipt by bytes.
