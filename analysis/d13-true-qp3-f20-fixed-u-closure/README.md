# Exact offline replay
 
Run `python3 unpack_parent.py` from the extracted directory to recreate the exact binary prerequisite. Root independently rebuilt the workers and matched the exact receipt for all 83 lanes. This is only the stated f20 subgroup.

This package closes a specific qp3 subgroup of the true fixed-U
D=13 bridge, with all original signed constraints. See PROOF.md.

On LP64 with Python 3.8+ and C++17/GMP development headers:

    sha256sum -c SHA256SUMS
    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 paired_crt_wide_product.cpp -lgmpxx -lgmp -o dual
    python3 verify_qp3_f20.py D13_fixed_U_mixed_q_order_caps.zip ./legacy ./dual --expect qp3_f20_receipts.json

Use --jobs 1 for serial replay. Run with Python assertions enabled.

The program pins the original archived scope and prior prime-floor
and phase exclusions, rebuilds the actual original controls, and
checks every masked lane in both directions. --expect requires
byte-for-byte receipt equality on the newly generated receipt.
The inherited threshold proof is separate and is embedded with its
previous sources; its legacy products are not all recomputed by
this invocation. The legacy binary runs the pinned real negative
controls. The last low qp2 pair is not evaluated by this entry point.
