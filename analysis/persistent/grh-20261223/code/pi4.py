"""From here: bash code/pi4.sh
Quick check of large receipts only: python3 -I -B -S code/pi4.py read
"""
from pathlib import Path
import sys,bisect,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spread import fk
dest=Path('code/receipts/pi4.csv')
def calc(program,values):
    data=''.join(f'{n}\n' for n in values)
    s=subprocess.check_output([program],input=data,text=True)
    r=[tuple(map(int,row.split(','))) for row in s.splitlines()]
    assert [v[0] for v in r]==list(values) and all(len(v)==3 for v in r)
    return r,s
def test(program):
    ps=[3]+list(fk.inert_primes(4,400000))
    pr=[v for v in range(5,400001,4) if fk.is_prime(v)]
    vals=sorted(set(range(1,1500))|set(range(1501,400000,311))|
                {v*v+i for v in range(50,633,3) for i in (-1,0,1)})
    for n,a,b in calc(program,vals)[0]:
        assert (a,b)==(bisect.bisect_right(pr,n),bisect.bisect_right(ps,n)),(n,a,b)
    print('both classes, small endpoints',len(vals),'PASS')
def ends():
    return [10**7,4*10**9]+[i<<31 for i in (2,8,16,32,64,128,256,257,272,384,512,768,1024,1280,1536,1792,2048)]
def read(path=dest):
    rows=[tuple(map(int,row.split(','))) for row in Path(path).read_text().splitlines()]
    assert [r[0] for r in rows]==ends()
    d={x:b for x,a,b in rows}
    assert d[4*10**9]-d[10**7]==94650316
    for j,z in [(34,381138900),(38,5432816255),(39,10575634156)]:
        assert d[1<<j]-d[10**7]==z
    assert d[257<<31]-d[1<<39]==39719587
    return d
def read_folds():
    d=read()
    extra=dest.with_name('pi43.csv')
    if extra.is_file():
        r=extra.read_text().splitlines()
        assert r[0]==dest.read_text().splitlines()[-1]
        rows=[tuple(map(int,line.split(','))) for line in r]
        assert [x for x,a,b in rows]==[n<<31 for n in range(2048,4097,256)]
        assert all(v[1]<w[1] and v[2]<w[2] for v,w in zip(rows,rows[1:]))
        d.update((x,b) for x,a,b in rows)
    upper=dest.with_name('pi44.csv')
    if upper.is_file():
        r=upper.read_text().splitlines()
        assert r[0]==extra.read_text().splitlines()[-1]
        rows=[tuple(map(int,line.split(','))) for line in r]
        assert [x for x,a,b in rows]==[n<<31 for n in range(4096,4609,128)]
        assert all(v[1]<w[1] and v[2]<w[2] for v,w in zip(rows,rows[1:]))
        d.update((x,b) for x,a,b in rows)
    beyond=dest.with_name('count44.csv')
    if beyond.is_file():
        r=beyond.read_text().splitlines()
        assert r[0]==upper.read_text().splitlines()[-1]
        rows=[tuple(map(int,line.split(','))) for line in r]
        assert [x for x,a,b in rows]==[n<<31 for n in range(4608,6145,128)]
        assert all(v[1]<w[1] and v[2]<w[2] for v,w in zip(rows,rows[1:]))
        d.update((x,b) for x,a,b in rows)
    last=dest.with_name('last44.csv')
    if last.is_file():
        r=last.read_text().splitlines()
        assert r[0]==beyond.read_text().splitlines()[-1]
        rows=[tuple(map(int,line.split(','))) for line in r]
        assert [x for x,a,b in rows]==[n<<31 for n in range(6144,8193,128)]
        assert all(v[1]<w[1] and v[2]<w[2] for v,w in zip(rows,rows[1:]))
        d.update((x,b) for x,a,b in rows)
    return d
if __name__=='__main__':
    if sys.argv[1]=='read':
        for n,b in read().items():print(n,b)
    else:
        test(sys.argv[1])
        a,s=calc(sys.argv[1],ends())
        f=Path('.work/pi4.csv');f.write_text(s)
        d=read(f)
        print('P208 and full counts through 2^39, block 256 PASS')
        print('target counts 2^40 to 2^42',*(d[1<<i]-d[10**7] for i in (40,41,42)))
