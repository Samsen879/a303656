"""Replay the supplied localized calculation and print its exact endpoints."""
from runpy import run_path
from fractions import Fraction

v = run_path("inputs/localized.py")
lo, hi, known = (v[key] for key in ("lo", "hi", "D0"))
assert known+Fraction(81628, 10**9)<lo<hi<216*v["e83"]
for label, value in (("lower cost",lo),("upper cost",hi),("known energy",known),
                     ("remaining budget sufficient below",lo-known)):
    print(label,value)
