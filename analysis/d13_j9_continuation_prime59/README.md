# D13 j=9 mod-59 continuation after #3063

The original signed keys (166753,1) and (9809,1) are excluded.
There are 30 open keys in the original 74-key scope.

| Key | Mod-17 depth | Live bands | Inherited bands | Through mod 43 | Through mod 59 | Stock cover | Product gcd |
|---|---:|---:|---:|---:|---:|---|---:|
| (166753,1) | 2 | 17 | 4 | 18,923 | 6,278 | {31} | 1 |
| (9809,1) | 1 | 1 | 22 | 18,569 | 6,310 | {31} | 1 |

The old gates leave 37,492 candidates, beyond the 30,000 cap.
The one new unit gate leaves 12,588. Every scalar stock gcd
is 1. The 4 and 22 inherited bands account for 5,879,314,395
and 549,715,895,991 signed addresses, respectively.

## Replay

Start from [the immutable #3063 package](https://github.com/Samsen879/a303656/blob/2a6e4fda819be2cf2cf98cc2cdd0b5e975cd1cb6/analysis/d13_j9_consecutive_ledger_fold/README.md).
Use its native input directory and prior packages. `--prior-3063`
supplies its SHA-pinned `fold.py`, `ledger_chain.json` and `receipt.json`.
`continuation.json` declares the appended step and bounded gate policy.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063
python3 -B replay.py "$@" --baseline-only
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" --product-only --key 166753 1 | cmp key_166753_1.json -
python3 -B replay.py "$@" --product-only --key 9809 1 | cmp key_9809_1.json -
```

The product-only path does no per-address stock gcd. Omitting
the mode flag runs the exact scalar path. Each key file contains
the complete live and inherited band certificate and a digest
binding it to the collective receipt.

## Ledger and gate

The #3063 prefix fold is reused and must reproduce the exact audit
recorded in the immutable #3063 receipt. The appended step checks
the prior ordered key hash, the input scope, complete unit closure
and the cumulative key count. The sequence is 38 to 36 to 34 to 32.
The native arithmetic engine is imported by the same single ledger
hook. No earlier scalar checks are rerun.

Prime 59 is the first unused prime above 43 after the existing
47 and 53 checks. The stock floor and both actual denominators
justify a unit gate. For the true receiver, modulo 59 the trace is
\(T=8e^{-1}-56e\), with radicands \(56-T^2\) and \(36-T^2\).
There are 20 accepted nonzero e classes. Each is translated by
the actual E for its signed key. The engine verifies both the
unit-inverse and cleared-denominator calculations.

The baseline is reproduced separately. In each band the trial
must have the same original cover and all baseline counts.
The exact pre-gate histogram of u modulo 59 reproduces the
old total and its accepted-class sum reproduces the new total.
The adverse control has u=821024945310979218237889 in (166753,1),
at retained band 1 and index 28374. It is an original-height
address that passed the baseline gates. The true mod-59 radicands
are (51,31). The latter is a nonsquare. The literal N/e has
nonzero remainder, so this control is only a necessary-gate test.

The signed domains retain the previously verified depth-two and
depth-one checks at 17. Every surviving allocation for both keys
contains a block-31 prime. The checker verifies stock ownership
in the original dividend. On a nonunit it retains the address,
tests literal N/e and checks both integer squares if integral.
Both signed certificates have zero nonunits.
