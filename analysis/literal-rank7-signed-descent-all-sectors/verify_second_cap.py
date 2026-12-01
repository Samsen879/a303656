from runpy import run_path
from pathlib import Path
root=Path(__file__).resolve().parent
cert=run_path(str(root/'verify_larger_cap.py'))
run_path(str(root/'verify_second_row.py'))
hits=cert['hits']
new = 695397421250440249059968521511
assert [(j, i) for j, i, D, Q, ok in hits if ok and Q < D*new**2] == [
    (676, 20173), (715, 19836)]
assert [(j, i) for j, i, D, Q, ok in hits if ok and Q < D*(new+1)**2] == [
    (676, 20173), (715, 19836), (727, 13476)]
print('PASS: second larger cap and one-step successor boundary')
