# Offline replay and pins

Run with Python 3.10 or later and assertions enabled.

    python -B verify_prefix.py /path/to/common/parent

The parent contains the four predecessor directories alongside
this folder. It defaults to this folder's parent. The program
verifies the SHA-256 manifest and contents of the pinned
a303656-joint-pair-budget input, digest
f163e63a562686ee995824b264acbe326983791db0838a79549df62b67385ea1,
then independently verifies that input's three antecedents.
The frozen direct score and both original finite budgets are
reconstructed from these pins. The new collision-fibre lemma
and small controls are in deviation_fibre.py. ROOT_REPLAY.txt
comes from an isolated copy of the new source. All data and
tests use the Python standard library only.
