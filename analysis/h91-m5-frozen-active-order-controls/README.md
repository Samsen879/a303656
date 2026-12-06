# Literal frozen H91 order and ancestry controls

Re-run `python3 -I check.py` with the standard library. The exact E,S constants are copied from the frozen H91 fixture at commit 8533b1f43f34666b5a2f88700a3ab332e9ac614f, not a file on main. The replay independently uses high-to-low modular powering and an explicit finite cycle.

1. At the actual active inert prime p=466079, ord_p(gamma)=233039=397·587. The original step has order 397, whereas the old residual order is 587. The full root list has precisely t=89 and the exact lift W(Z_(E+89S))≡5281p mod p². Thus adding actual target activity does not make the old residual order at most the actual orbit period. The old address 211 is not a root.
2. The original p=66587 cycle has period 2561 and unique root t=1725, with t=0 not a root. On the genuine ordinary integer subprogression t=1725+170529307v for v≥0, the new step is identity modulo p²; its initial value W is 7562p mod p². Therefore its valuation is exactly 1 throughout that infinite subprogression, but p is not an original fixed factor. The frozen 9 positives, 47 negatives and e=73 are inherited by restriction. This draft does not claim independent replay of the 95-column mixed-order exclusion.
3. The separate actual parameter t=1197273090626 gives W≡266·1439⁴ modulo 1439⁵, an exact even-valuation ancestor endpoint. The p=769151 cycle is a further two-root control.

All are scoped controls for Web Pro M5; there is no tenth H91 positive or universal fixed-factor exclusion.
