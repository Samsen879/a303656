# Two literal D=13 seven-row witnesses

With frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d` and the original #1912 contract, two distinct positive integers exist in the actual D=13 middle-plus family. This is an existence result, not a classification and not a proof of A303656.

Take B=3^92378, C=3^22610, A=(B−C)/2 and S=(B+C)/2. The actual integer axes satisfy a|A and d|S, with ternary valuation pairs (0,19486) and (22610,21179). For both, retain the original orientation z=3−2i, the two literal Gaussian representations of n=25+U², the two heads, the original ordinary height, all 49 exact valuation cells, and all 42 inert tests. The distinct positive U have tags 1694572635 and 337744603 modulo 2^32.

Run `python3 -I -B compact_origin_certificate.py` for the original compact factor reconstruction. Run `python3 -I -B verify_axes.py` for the separate root verifier: literal minus axes, independent Möbius reconstruction of the plus axes, integer evaluation of both representations, and verification at the exact square precision. Both were replayed offline. No finite search count or floating point is needed for the claim.

Source: [round 5 P6](https://chatgpt.com/g/g-p-6a44ad9acd008191a2070bebdc60b616-malun-wen/c/6b0eeb2c-51e0-83e8-b84c-f9300a0e6231). Original broader archive SHA-256: `31b1f2e6764dc36ea7f1b47557000b5b22001070ebc30e086d0c318c206afdc8`. This draft does not certify the broader archive's finite-slice completeness or other transfer statements.
