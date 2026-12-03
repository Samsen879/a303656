"""Independently check all stored lane residues against each native stock."""
from json import loads
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import sys
r=loads(Path('receipt.json').read_bytes())
t=loads(Path('tail.json').read_bytes())
p=Path(sys.argv[1]).read_bytes()
assert sha256(p).hexdigest()==r['stock_sha256']
stock={int(i):int(h,16) for i,h in loads(p)}
assert r['key']==[55777,1] and r['phase']==8 and r['tag']==1694572635
terms=tiles=tests=0
for i,d in enumerate(r['lanes']):
    assert d['id']==i and d['span']==[0,d['terms']] and not d['hits'] and not d['pairs']
    assert d['count_tiles']==-(-d['terms']//r['tile'])
    assert set(map(int,d['individual_stock_gcds']))==set(d['smaller'])
    M=prod(stock[owner] for owner in d['smaller'])
    v=int(d['product_hex'],16)
    assert 0<v<M and gcd(v,M)==1
    assert all(gcd(v,stock[owner])==int(d['individual_stock_gcds'][str(owner)],16)==1 for owner in d['smaller'])
    tests+=len(d['smaller'])
    terms+=d['terms']
    tiles+=d['count_tiles']
assert (len(r['lanes']),terms,tiles,tests)==(18,82993696,1278,32)
assert r['fold']==dict(excluded=True,gaps=[],literal_divisors=0,terms=terms,tiles=tiles)
lane,start,end,low,high,n_even,n_odd=t['last_tile']
assert (lane,start,end)==(17,4587520,4610761) and high-low==279072*(end-start-1)
assert n_even+n_odd==23241 and t['tile_gcd']==1
assert t['omission']==dict(gaps=[[lane,start,end]],terms=terms-(end-start),whole_excluded=None)
print('PASS: 32 native owner gcds, exact lane totals and omitted last tile leaves the scope open')
