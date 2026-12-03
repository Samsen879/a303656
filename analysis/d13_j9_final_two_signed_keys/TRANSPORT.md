# Portable flat transport

The only packed values are four immutable individual plain JSON documents.
There is no nested archive or executable. Restore them before the README replay:

```sh
set -o pipefail
sha256sum -c TRANSPORT-SHA256SUMS.txt
python3 -I -B unpack_evidence.py
sha256sum -c SHA256SUMS
```

Restoration rejects missing or changed bytes. Keep the raw emitted JSONs for
checking the actual signed stock evidence or any later ledger imports.
