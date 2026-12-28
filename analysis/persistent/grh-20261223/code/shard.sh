#!/bin/bash
# Here: bash code/shard.sh low 512 1024 10 3 0
set -euo pipefail
export TMPDIR="$PWD/.work"
mode=$1; i=$2; j=$3; s=$4; d=$5; v=$6
(( s>=2 && s<16 && d>=2 && d<=256 && v>=0 && v<d ))
(( j<=1024 || ( i>=1024 && s<11 && j<=2048 ) ))
cut=16
if (( i>=1024 ));then cut=11;fi
extra=()
case "$mode" in
low) (( i>=256 && j>i && j-i<=512 ));;
sign) (( i==0 && j<=1024 ));extra=(-DBRIDGE_POLAR -DBRIDGE_SIGN -DBRIDGE_FUSED);;
*) exit 2;;
esac
if [[ $mode == sign ]] && (( j==1024 && s>=8 ));then extra+=(-DBRIDGE_WIDE_SLOT);fi
name=".work/${mode}${i}_${j}_${s}_$((s+1))_part${v}of${d}"
g++ -std=c++17 -Wall -Wextra -O3 -fopenmp -DBRIDGE_FRAMES -DBRIDGE_SHARD -DBRIDGE_LOW="$cut" "${extra[@]}" code/low.cpp -lzstd -o "$name"
timeout 9000 "$name" "$i" "$j" "$s" "$((s+1))" "$v" "$d" >"$name.csv" 2>"$name.log"
tail -1 "$name.log"
