"""Known classifier with only ordinate and near-norm signs changed.

This is a differential diagnostic under the original normalization assumptions,
not a newly audited classification and not evidence for an exact new support.
"""
from pathlib import Path

source=Path("sources/root/verify.py").read_text()
for old,new in [
    ("H = mul([1,3],mul(G,shift(J,-1)))","H = mul([3,1],mul(G,shift(J,-1)))"),
    ("!= (-1)**(r+m)%4","!= (-1)**r%4"),
    ("    assert left == ([survivor] if r == 16 else [])","    # Observe survivors without assuming the negative-twist output."),
]:
    assert source.count(old)==1
    source=source.replace(old,new)
exec(compile(source,"corrected-sign diagnostic","exec"),{})
