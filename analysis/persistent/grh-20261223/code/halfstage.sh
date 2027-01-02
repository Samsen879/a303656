#!/bin/bash
# From here: bash code/halfstage.sh save 44 14 50  # then use 'load'
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 2600000
part="$1"; shift
p=".work/mid_$1_$2_$3"
if (($#>3));then p="$p"_test;fi
export STAGE_INPUT="$p.aux.gz" STAGE_LOG="$p.s1.txt"
d=(-DHALFGRID -DFIVEGATE -DOLDSHIFT -DSHIFTCRT -DCOUPLE -DCOMBINED -DBOOST -DTANGENT=0 -DSLOPE -O3 -Wall -Wextra -std=c++17)
case "$part" in
    save)
        a="$p.s1"
        mode=-DSAVE_PRELIMINARY
        ;;
    load)
        sha256sum -c "$p.s1.sha256"
        a="$p.s2"
        mode=-DLOAD_PRELIMINARY
        ;;
    *) exit 2;;
esac
g++ "$mode" "${d[@]}" code/firsteight.cpp -lgmpxx -lgmp -lz -o "$a"
timeout 9900 "$a" "$@" >"$a.txt" 2>"$a.log"
if [[ "$part" = save ]]; then
    sha256sum "$STAGE_INPUT" "$STAGE_LOG" >"$p.s1.sha256"
    cat "$p.s1.sha256"
    wc -c "$STAGE_INPUT"
else
    head -n "$(wc -l < "$STAGE_LOG")" "$a.txt" | cmp - "$STAGE_LOG"
    if [[ -e "$p.txt" ]];then cmp "$p.txt" "$a.txt";else cp "$a.txt" "$p.txt";fi
    tail -n1 "$a.txt"
fi
tail -n2 "$a.log"
