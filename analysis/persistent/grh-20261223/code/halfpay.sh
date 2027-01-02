#!/bin/bash
# Here: bash code/halfpay.sh
set -euo pipefail
export TMPDIR="$PWD/.work"
for k in 31 97;do
  for t in 0_38 1_38 2_46 2_47 3_46 1_46 3_47;do
    [[ $k:$t == 31:3_47 || $k:$t == 97:1_46 ]] && continue
    IFS=_ read -r c j <<<"$t"
    if (( c!=0 && (k!=31 || c!=1) ));then
       bash code/halfrot.sh "$k" "$c" "$j"
       cmp ".work/halfrot_${k}_$t.csv" "code/receipts/halfrot_${k}_$t.csv"
    fi
    n=0
    if (( c==2 || (c==1 && j==38) ));then n=32;fi
    python3 -I -B -S code/halfprice.py 6 "$k" "$c" "$j" "$n" | cmp - "code/receipts/halfprice_6_${k}_$t.txt"
  done
done
