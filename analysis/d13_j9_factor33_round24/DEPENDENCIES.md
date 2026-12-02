# Exact replay dependencies

- [A303656 #2988](https://github.com/Samsen879/a303656/pull/2988)
  at commit `23bdadf34e1cb363b71da8996e6250a1bf5afd5d`, directory
  `analysis/d13-j9-block33-eight-lanes-and-first-tile`, supplies the
  eight original lanes, exact quotient formula, signed bounds and
  initial lane-2 unit tile.
- [A303656 #2991](https://github.com/Samsen879/a303656/pull/2991)
  at commit `fd82b364060fc7088691f68b7b1c86ac1e089604`, directory
  `analysis/d13_j9_factor33_six_tiles`, is the public source mirror
  of the exact six-tile carry-in. Its `ancestor` carries the #2988
  inputs. The six-tile source bundle used locally has SHA-256
  `813bfca40c46d803647f19145d292d00cf4d46edc9d8e5b594a7673d04d681b1`.

Point `--prior` at the unpacked six-tile directory or its byte-matching
public source directory. The driver pins and authenticates the five
required six-tile files and invokes their transitive #2988 checks. It
then independently reconstructs the numeric carry product. No ZIP
archive, raw input, binary, host lease, or execution log is staged here.
