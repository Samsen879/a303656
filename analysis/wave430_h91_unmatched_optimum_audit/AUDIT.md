# Independent audit of the unmatched-plus-reads optimum

This audit pins [#3141](https://github.com/Samsen879/a303656/commit/bffafae837bb4fe4a5339c01d3a1f16ab32454a4). It independently verifies the global objective E−2J+R over all 20,000,001 allowed widths, not the separate E+R objective of #3136.

It rebuilds 290 periodic compatibility classes, checks tail charges and integer ranges, and uses exchanged-coordinate CRT to verify 12,975 first-screen widths and all 13 final literal widths. The unique best and second costs are 123,009 at 1999999996826844 and 131,370 at 2000000006444778. The 137,471 rejection floor pertains only to widths passed by stage one and rejected by stage two. This is a finite event-work certificate, not an advertised speedup.

After assembling the pinned source layout documented by the script, run `python3 -I -B A303656_Wave430.py ASSEMBLED_EVIDENCE_ROOT | cmp wave430-root.log -`. The archived independent output is deterministic.
