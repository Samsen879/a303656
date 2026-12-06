# Public receipt chain

The fixed-U signed allocation and terminal closure are scoped in
`README.md`. The earlier branch/source certificates are listed
here so a checker can retrieve the exact version rather than the
moving head of an open PR:

- Block 31: [#2968](https://github.com/Samsen879/a303656/pull/2968)
  and independent audit [#2973](https://github.com/Samsen879/a303656/pull/2973).
- Block 30: [#2984](https://github.com/Samsen879/a303656/commit/588da7b3ceb1565da717af69d9551723bcea9454)
  and independent audit [#2990](https://github.com/Samsen879/a303656/commit/b2b31d600a93dea6cf8a617055a0f21213c23a0c).
- Original eight block-33 lanes and first tile:
  [#2988](https://github.com/Samsen879/a303656/commit/23bdadf34e1cb363b71da8996e6250a1bf5afd5d).
- Six-tile carry:
  [#2991](https://github.com/Samsen879/a303656/commit/fd82b364060fc7088691f68b7b1c86ac1e089604).
- Next 24 and 32 tiles:
  [#2996](https://github.com/Samsen879/a303656/commit/e0245aa90e0752779e85f1c877278c81b6a7c7a9),
  [#3001](https://github.com/Samsen879/a303656/commit/08bcccce3c09e63e5299ad3080d3f88ed10ae879).
- Two further checkpoints:
  [#3007](https://github.com/Samsen879/a303656/commit/a3d5e0cc6a34b57a5bf729436f15d5bc92153316),
  [#3010](https://github.com/Samsen879/a303656/commit/74c86da46574743ff48cd1477424fcec8ce6be8f).
- Clipped predecessor:
  [#3013](https://github.com/Samsen879/a303656/commit/eb0eb2a4eadad9ed71cbbe89a0e2977545cfc80d).

The plain-text compact block-33 fold needs the pinned predecessor
chain and no raw binary archive. The optional full signed-allocation
handoff also needs the earlier original source/stock archives listed
in `README.md` and validated by `handoff.py`. They are not republished
with this delta. The residual-prime floor is an inherited premise.
