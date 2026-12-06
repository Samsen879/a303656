# Assemble the twelve-sector audit using public GitHub artifacts

Start with this final PR's flat files. Copy the following exact predecessor files into this same directory. The original digest list HIGH-S-FINAL.SHA256 authenticates the overlay.

| Predecessor | Files |
|---|---|
| [#3169](https://github.com/Samsen879/a303656/pull/3169) | OWNER35.REPLAY.txt, check_high_s.py, check_owner35.py |
| [#3173](https://github.com/Samsen879/a303656/pull/3173) | OWNER35-TAG1.receipt.json, audit_next_sector.py |
| [#3176](https://github.com/Samsen879/a303656/pull/3176) | OWNER33-TAG1.receipt.json |
| [#3180](https://github.com/Samsen879/a303656/pull/3180) | OWNER33-TAG17.receipt.json, audit_owner33_tag17.py |
| [#3183](https://github.com/Samsen879/a303656/pull/3183) | OWNER32-TAG1.receipt.json, audit_owner32_tag1.py |
| [#3187](https://github.com/Samsen879/a303656/pull/3187) | OWNER32-TAG17.receipt.json |
| [#3191](https://github.com/Samsen879/a303656/pull/3191) | OWNER31-TAG1.receipt.json, audit_owner31_tag1.py |
| [#3194](https://github.com/Samsen879/a303656/pull/3194) | OWNER31-TAG17.receipt.json |
| [#3197](https://github.com/Samsen879/a303656/pull/3197) | OWNER30-TAG17.receipt.json, audit_owner30_tag17.py |
| [#3201](https://github.com/Samsen879/a303656/pull/3201) | OWNER29-TAG17.receipt.json, audit_owner29_tag17.py |
| [#3204](https://github.com/Samsen879/a303656/pull/3204) | OWNER30-TAG1.receipt.json |

Use the exact caps and handoff listed in HIGH-S-COVERAGE.md. No prior patch files are needed with the byte-identical public flat overlay. The same final two-stage replay consumes the predecessor receipts and reconstructs the native ledger and final sector.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-final-high-s.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
