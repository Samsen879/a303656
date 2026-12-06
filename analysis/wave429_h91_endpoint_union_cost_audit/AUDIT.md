# Independent audit of the frozen H91 endpoint-union objective

The [exact #3136 package](https://github.com/Samsen879/a303656/commit/cfb49c3cc067d25c1b51e8e0dee102171b81d326) proves global optimality for gated endpoint events plus literal high-layer reads. Independent union and repair reconstructions return unique best width 1999999996826844, with 131,473 gated events and 60 reads, and a lower bound of 140,171 on every other width in the stated integer band. Native controls exercise a positive repair, multiplicity triples, and same-step cancellation.

This audit does not itself prove the unmatched global result: in #3136 the unmatched cost 123,009 was only compared over thirteen scored widths. A later independent source package, [#3141](https://github.com/Samsen879/a303656/pull/3141), provides a separate all-width argument for that different objective.

After assembling the byte-pinned dependencies in the layout documented by the audit script, use `python3 -I -B A303656_Wave429.py ASSEMBLED_EVIDENCE_ROOT | cmp wave429-root.log -`. The published audit includes no generated executables.
