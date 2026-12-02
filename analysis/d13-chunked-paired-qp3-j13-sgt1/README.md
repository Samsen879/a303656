# Paired chunked replay of the s>1 fixed-U low-s qp3 j=13 subset

Exactly 72 complete original signed windows and 122 closed chunks are replayed. Five previously empty windows recur and 67 previously open windows close. The two s=1 windows at j=13 are not included. The broader outstanding ledger falls from 897 to 830.

Recreate the caps ZIP and the cross-phase receipt from [#2691](https://github.com/Samsen879/a303656/pull/2691) and [#2719](https://github.com/Samsen879/a303656/pull/2719). Put both files in the same directory named `parent` below; their exact bytes are pinned. The preceding full native j=14 result is [#2742](https://github.com/Samsen879/a303656/pull/2742).

    sha256sum -c SHA256SUMS
    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 index_selector.cpp -o selector
    timeout 600 python3 -IB verify_qp3_j13_chunked.py parent ./legacy ./selector --expect qp3_j13_receipt.json --segments qp3_j13_segments.jsonl
    python3 -IB verify_segment_conservation.py qp3_j13_receipt.json qp3_j13_segments.jsonl

The replay independently reconstructs the segment JSONL already byte-compared in the sealed root run. It is not shipped redundantly. Its SHA-256 is `a2785659e672ca188fa5cc245ff4e33e0fd976089993fe12511fa657734a37bb`. The exact final JSON is included. Archived root measurements are machine-specific.
