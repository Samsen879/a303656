# Offline replay and source pins

Run Python 3.10 or later with assertions enabled.

    python -B verify_joint_rows.py /path/to/common/parent

The parent directory holds the pinned predecessors beside this
folder if omitted. The entry point checks the earlier-block
source and replay manifest, SHA-256
af925b53f95c586cb4929cf9bed5e570d5d8144caba5958a3fe6c4cbffe68fe7,
and invokes its audit of the underlying source pins.
All arithmetic and native checks use the standard library.
The marked laws, packed convolution, and terminal estimate
are in joint_rows.py. The entry point replaces just the
signed prefix in the existing arithmetic ledger.
ROOT_REPLAY.txt is from an isolated copy of the final source.
