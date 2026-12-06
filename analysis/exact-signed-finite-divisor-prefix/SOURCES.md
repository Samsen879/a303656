# Inputs and exact replay

| Local archive | SHA-256 | Input |
|---|---|---|
| a303656-finite-window-interface.zip | 7d5d1faa8f08d609e833a4864d2fb41b8738b0b91e3d29a60793624ccaf6652e | original first, prefix and physical-repeat bounds |
| a303656-active-signed-tail.zip | 3c9334e26213eb5173dde65e0528d2e6f822621332825ced9175281f57f422bd | frozen weights, joint kernels, limiting and finite signed-tail allowance |
| a303656-conductor-average.zip | 86118c6ed512d36d6ee24a827ea17b0cd6289ff7466154125d1bd7ece02c16f3 | independent analytic unequal-shift allowance |

The new source is **prefix_arithmetic.py** and **verify.py**.
All other Python modules are copied byte for byte from the
active signed-tail archive. They contain the independently
pinned kernels, first-moment constants, frozen score construction
and tail budget used by the replay.
