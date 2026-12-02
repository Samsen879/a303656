#!/usr/bin/env bash
set -euo pipefail
for i in 7 9 10; do
  (
    until test -f "receipts/old$i.json"; do sleep 5; done
    python3 -I -S -B -c 'import json,sys; assert json.load(open(sys.argv[1]))["exit_code"]==0' "receipts/old$i.json"
    case "$i" in
      7) fp=2f9780f7c818d35ec2dcd3328c319f8b78c7cf88e5cd41e27c85396cb79b1b2f ;;
      9) fp=76fd2dafd0c8ec84639ffe9a733b6a67e0ebbe4f6404501cd2775dfc7e1b4fce ;;
      10) fp=e6d1edc7b604beb3cd637ee436795f3318f656084a4aa0979ad2e64138c32b34 ;;
    esac
    python3 -I -S -B run-receipt.py "1189-selected-$i" timeout 360s \
        python3 -I -S -B -u sources/1189/next57910.py "$i" sources/1163/next15.py \
        inputs/verify1134.py inputs/partition14.py inputs/lift15_four.py inputs/raw_k51.py \
        inputs/771 "receipts/old$i.stdout" "$fp"
  ) &
done
wait
