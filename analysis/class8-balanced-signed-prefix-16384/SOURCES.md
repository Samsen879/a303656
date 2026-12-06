# Replay and source pins

Run with Python 3.10 or later and assertions enabled.

    python -B verify_balanced.py /path/to/common/parent

The predecessor directories sit beside this folder unless
an explicit common parent is supplied. The verifier audits
all their manifests and the files in them. The direct prefix
input is a303656-deviation-fibre-prefix, manifest SHA-256
c716563d88749f2eb944cf20b0d5bd2e3074aec7873739f25273e54a8dfb2aeb.
The inherited joint pair budget is a303656-joint-pair-budget,
manifest SHA-256
f163e63a562686ee995824b264acbe326983791db0838a79549df62b67385ea1.
The joint budget identifies its three underlying antecedents.
The signed weights and endpoint comparison are reconstructed
from the audited inputs. The new code is balanced_fibre.py.
ROOT_REPLAY.txt is output from an isolated run of the entry
point of this folder, using only the standard library.
