from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
compressed = run_path(str(root/"independent.py"))["seeds_alt"]
source = (root/"sources/pr-1420/verify.py").read_text()
begin = source.index("def seeds(d, delta):")
end = source.index("def mul(", begin)
replacement = """def seeds(d, delta):
    p,_ = unit(d)
    lim = delta*(isqrt(2*p)+1)//2+1
    return compressed(d,delta,lim)[0]

"""
assert "return out" in source[begin:end]
exec(compile(source[:begin]+replacement+source[end:], "pinned-pr-1420-with-compressed-seeds", "exec"),
     {"compressed":compressed})
