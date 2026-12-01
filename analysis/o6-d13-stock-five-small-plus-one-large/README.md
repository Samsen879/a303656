# Exact all-five-small census on the original D=13 stock

### Complete integer family checked

The replay takes the gcd and lcm of the three actual \(a_i\), refines their variable factor into pairwise coprime integer factors using the cyclotomic and anchor gcds, and adjoins the genuine complementary factor \(647\). It independently allows both placements of \(P,Q,73\). The script defines every factor deterministically, including any composite factor held together.

The eight panels contain \(412316860416\) distinct divisor allocations in total before height and residue filtering. A sorted half-product join enforces exact height and the necessary residues modulo \(32\cdot13\cdot73\cdot53\). It emits only \(33552\) pairs for the exact small-row checks. Every surviving pair is reconstructed and tested against all seven rows and all 42 inert conditions.

| In \(a\), in order \(P,Q,73\) | Height and residue join | Five exact and all inert | Six or more |
|---|---:|---:|---:|
| 000 | 4377 | 0 | 0 |
| 001 | 4259 | 0 | 0 |
| 010 | 4199 | 2 | 0 |
| 011 | 4194 | 1 | 0 |
| 100 | 4129 | 0 | 0 |
| 101 | 4210 | 0 | 0 |
| 110 | 4086 | 0 | 0 |
| 111 | 4098 | 0 | 0 |

This exhausts the all-five-small pattern within the specified factor family across all its trace residues. Unrestricted minus divisors, including internal splits of a composite factor held together by this construction, remain open.


`python3 -I -B check.py` independently matched all eight counts and hashes. Only three survivors of all five small and all inert were found, none has either large row. This closes the two patterns requiring all five small, not the other five by itself. Together with #2251, every six-of-seven pattern is excluded on the defined stock only.
