"""Independent directed hybrid mesh at the newly audited fixed s62 point."""
from hashlib import sha256
from pathlib import Path

path=Path(__file__).resolve().parent/"sources/inherited-independent-tail.py"
raw=path.read_bytes()
assert sha256(raw).hexdigest()=="f39d52fda5ff7ca28fd547cf27da2b53c5385affd834c98cfb2b8f633c58a6f1"
source=raw.decode()
old="assert LZ>40 and ln(F(H3))[0]>F(251,12)"
new="""assert LZ>40
    assert ln(F(3))[0]-log2[1]/H3>F(2197,2000)
    assert ln(F(H3))[0]+ln(F(2197,2000))[0]>F(250637,12000)"""
assert source.count(old)==1
ns={"__name__":"audit"}
exec(compile(source.replace(old,new),str(path),"exec"),ns)
bound=ns["for_point"](2**60,32768**2,17947**2)
assert bound[-1]<=1458936283,bound
print("native s62 independently directed ceiling",*bound)
