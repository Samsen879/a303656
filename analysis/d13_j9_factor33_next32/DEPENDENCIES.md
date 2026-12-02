# Pinned continuation dependencies

- [A303656 #2988](https://github.com/Samsen879/a303656/pull/2988),
  commit `23bdadf34e1cb363b71da8996e6250a1bf5afd5d`, supplies the
  original eight-lane signed arithmetic and first calibrated tile.
- [A303656 #2991](https://github.com/Samsen879/a303656/pull/2991),
  commit `fd82b364060fc7088691f68b7b1c86ac1e089604`, provides the
  public six-tile carry-in at `analysis/d13_j9_factor33_six_tiles`.
  The exact six-tile source distribution has SHA-256
  `813bfca40c46d803647f19145d292d00cf4d46edc9d8e5b594a7673d04d681b1`.
- The separately staged round24 source has manifest SHA-256
  `a601743bb3346e429c41d40175a5673140b30c30765b54ddbe4de05d8ca3d4cb`
  and cumulative fold SHA-256
  `cfb82443ccc8a6cff36ded2214c84b13a4ef014d678ee4606a51ce7423cba571`.
  This is the immediate checkpoint.

The checkpoint driver pins the exact round24 source, plan, fold,
cursor and measurements and uses that verifier to reconstruct
the complete preceding arithmetic fold. It binds the next 32
schedule entries to that cumulative fold. Numerical evaluation,
four retiles, scalar checking, atomic seal creation, serial lock,
and the persistent deadline are the pinned round24 code.
This directory adds the checkpoint adapter and compact receipts.
