# Source pins and offline replay

| Local archive | SHA-256 | Included material |
|---|---|---|
| a303656-native-tail.zip | 3517fda562aa05d32074431f246be93ea1f8c011293024b55709a6a2d2eb749e | All unchanged Python modules and sources/NATIVE_TAIL_INPUT.md for shared signed rows, exact types and the frozen score |
| a303656-class8-onset.zip | fdc31424bbc5313acdd8f7a6952e076a8376e1bfa490442c487b61b8db2d4964 | sources/ONSET_INPUT.md and sources/ONSET_REPLAY.txt for the growing conductor bound, previous onset and directed comparator |
| a303656-finite-window-interface.zip | 7d5d1faa8f08d609e833a4864d2fb41b8738b0b91e3d29a60793624ccaf6652e | sources/FINITE_INPUT.md for the original prefix, first-moment and repeat allowances |

The adaptive proof and **verify.py** are new. All other
Python modules retain identical bytes from the native-tail archive.
The build checks every named digest and copied member, and the
earlier support and square-drop brackets against the exact
constants in the replay.

Run **sha256sum -c SHA256SUMS** to check local files and
**python3 -B verify.py** to replay with the standard library.
