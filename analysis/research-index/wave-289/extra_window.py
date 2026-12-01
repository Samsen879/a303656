"""Check the older signed branch and the separate split-five cap boundary."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path

root=Path(__file__).resolve().parent
window=root/"window.py"
body=window.read_bytes()
assert sha256(body).hexdigest()=="c8d3858f7c1660c55aae744254f69ed195cf39f8f52752b3e18ac200bd7092c2"
s=body.decode()
def replay(text):
    env={"__file__":str(window),"__name__":"audit"}
    exec(compile(text,str(window),"exec"),env)
    buf=StringIO()
    with redirect_stdout(buf):
        env["gates"]()
    return buf.getvalue().splitlines()
start="((F(2767992875,10**24),904194963),(F(743408440,10**24),657741832),(F(743408441,10**24),657741833))"
assert s.count(start)==1
out=replay(s.replace(start,"((F(1047878802,10**24),695459221),(F(1047878803,10**24),695459222))"))
assert len(out)==4
print("older #2368 split-five cap boundary")
print("\n".join(out))

# Restore both frozen 3/2 band branches, and keep the old certified lengths.
t=s[:s.index("    a=a.replace(")]+s[s.index("    ns, nt = "):]
t=t.replace(start,"((F(2767992875,10**24),None),)")
t=t.replace("    assert ns[\"BASE\"]+904194963+2==224202489201373\n","")
out=replay(t)
assert len(out)==2 and all("587546941" in line for line in out)
print("old 3/2 signed charge on same point")
print("\n".join(out))
