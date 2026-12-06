# Output-sensitive alternate join

The original count-only signed-prefix replay and files remain unchanged. This alternate implementation uses one base index keyed by (signed orientation, R modulo 29, R modulo 1181). For each minus record query the four distinct sign pairs and clip each bucket at the literal height. On the resulting exact base hits, check the two forbidden square residue sets directly. Every accepted address equals the original signed-prefix and direct address sets, not merely the number of addresses.

The frozen 14,544 by 3,759 menu uses 58,176 prefix probes rather than 1,454,400 and inspects exactly 1,273 height-valid base hits. 191 fail modulo 29 squared, six fail modulo 1181 squared, two fail both, and 1,078 pass both. These are operation counts, not a wall-clock benchmark. When the base bucket output is large, the signed count-only join remains useful. No new witness or scope expansion.

Run `python3 -I -B replay_sparse.py PATH_TO_STOCK` with the same SHA-pinned stock as the original verifier. The variants also agree on every physical and inert control afterwards.
