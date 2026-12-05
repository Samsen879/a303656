# W3a: audit of frozen ppm premises

Scope: [W3a referee protocol](../_seed/prompts/W3_ppm_premises_referee.txt), [K05 premise packet](../K05/W3_packet.md) from commit `ed00eaa716c576f4b834d33aba66968f378f70da` (SHA-256 `66e310f77ead98f989dee448e931a15b5f6f8c0a3d3cee659ea648a6a8f72755`). This is an AI review; human review is pending. No new bound or proof of A303656 is claimed.

- [Final referee card](REFEREE_CARD.md): accept with corrections. The frozen ppm values and published onsets remain unchanged. The original shifted-convolution step with the explicit divisor bound and the same-reference-modulus transfer merits a second referee.
- [Terminal premise and inequality trace](R9.md): original quantifiers, rounding slack, source-linked corrections and unresolved historical provenance. The exact full source set is indexed in [source-manifest.json](source-manifest.json). Local artifact links were removed from the published Markdown.
- [Standalone terminal replay](terminal-replay.zip): frozen inputs needed for the last numerical check, not the full historical source archive. The complete audit archive is identified by SHA-256 `419edbea2a6320e9b8039cb39e84a100d1e14fb525e25839a24d612cc726d33a`. Replay with Python 3.12+ and the standard library:

```sh
unzip -q terminal-replay.zip -d w3a-replay
cd w3a-replay
python3 -I -B replay.py --export rerun
cmp rerun/terminal.json exact/terminal.json
cmp rerun/cells.json exact/cells.json
```

The archive reviewer ran the replay and obtained byte-identical outputs for 20 published upper bounds and 216 model cells; this verifies exact terminal arithmetic, not the external analytic theorems, infinite tails or counts of actual exceptional integers.
