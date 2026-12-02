"""Regenerate exact rows with the fixed producer; independently verify them before rounding."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations_with_replacement
import subprocess
import json

ROOT=Path(__file__).resolve().parent
source=ROOT/'sources/1090/qr_rank.cpp'
code=source.read_text()
needle='    for (int j=0; j<n; ++j) {\n        for (int i=0; i<n; ++i) {\n            I x;'
assert code.count(needle)==1
bridge='''    for (const auto& row : B) {
        for (const auto& v : row) std::cout<<v.get_str(16)<<' ';
        std::cout<<'\\n';
    }
'''
with TemporaryDirectory() as tmp:
    path=Path(tmp)
    cpp=path/'emit.cpp'
    exe=path/'emit'
    cpp.write_text(code.replace(needle,bridge+needle))
    subprocess.run(['g++','-O3','-std=c++17',str(cpp),'-lgmpxx','-lgmp','-o',str(exe)],check=True)
    raw=subprocess.check_output([exe],timeout=240)
rows=raw.splitlines(keepends=True)
assert len(rows)==21
exact=[[int(h,16) for h in r.split()] for r in rows[:10]]
assert all(len(r)==10 for r in exact)
P=5**170000
C,U=20186395111860173428050,696150
K=C-U*(127*103*131*151+1)//2
vals=[1]+[pow(3,a//2,P) for a in (C,K+U,K)]
g=[x*y%P for x,y in combinations_with_replacement(vals,2)]
assert g[0]==1
assert all(sum(v*w for v,w in zip(row,g))%P==0 for row in exact)

def det_bareiss(M):
    A=[row[:] for row in M]
    sign=last=1
    for k in range(len(A)-1):
        i=next(i for i in range(k,len(A)) if A[i][k])
        if i!=k:
            A[k],A[i]=A[i],A[k]
            sign=-sign
        p=A[k][k]
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                A[i][j],rem=divmod(p*A[i][j]-A[i][k]*A[k][j],last)
                assert rem==0
            A[i][k]=0
        last=p
    return sign*A[-1][-1]

assert abs(det_bareiss(exact))==P
rounded=[[v//(1<<39000) for v in col] for col in zip(*exact)]
assert rounded==[[int(v) for v in row.split()] for row in rows[10:-1]]
assert b''.join(rows[10:])==(ROOT/'sources/1090/basis-rounded.out').read_bytes()
print(json.dumps(dict(kernel_members=10,abs_det="5^170000",rounded_exact_match=True,
                      exact_hex_rows_sha256=sha256(b''.join(rows[:10])).hexdigest()),sort_keys=True))
