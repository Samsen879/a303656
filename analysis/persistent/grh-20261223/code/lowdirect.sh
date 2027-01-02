#!/bin/bash
# Replay from the GRH directory: bash code/lowdirect.sh build && bash code/lowdirect.sh check
set -euo pipefail
ulimit -c 0
ulimit -v 921600
export TMPDIR="$PWD/.work" OMP_NUM_THREADS=1
case "$1" in
    build)
        mkdir -p .work/lowdirect-tmp
        TMPDIR="$PWD/.work/lowdirect-tmp" g++ -pipe -std=c++17 -Wall -Wextra -Wshadow -O3 \
            code/lowdirect.cpp -o .work/lowdirect
        TMPDIR="$PWD/.work/lowdirect-tmp" g++ -pipe -std=c++17 -Wall -Wextra -O3 \
            code/lowdirect_tail.cpp -lgmpxx -lgmp -o .work/lowdirect-tail
        ;;
    high)
        timeout 2400 .work/lowdirect-tail 241 46
        ;;
    low|check|price)
        python3 -I -B -S code/lowdirect.py "$@"
        ;;
    *)
        echo 'Modes are build, high, low [first last], check, price' >&2
        exit 2
        ;;
esac
