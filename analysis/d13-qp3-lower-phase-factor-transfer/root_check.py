"""Independent cold checks for full-scope census and certified corner arithmetic."""
from json import loads
from math import isqrt
from pathlib import Path
def read(p):
    return loads(Path(p).read_bytes())
phase, corner=read('receipt.json'), read('corner.json')
if phase['original_height'] != corner['original_height'] or phase['original_denominator'] != corner['denominator']:
    raise ValueError('literal range disagrees')
retired, empty, remaining=0,0,0
for row in phase['phases']:
    windows=row['windows']
    assert len({tuple(w['key']) for w in windows})==74
    empty+=sum(w['projected']==0 for w in windows)
    retired+=sum(w['projected']>0 and w['refined']==0 for w in windows)
    remaining+=sum(w['refined']>0 for w in windows)
    for w in windows:
        assert 0<=w['refined']<=w['transfer']<=w['projected']
assert (retired,empty,remaining)==(112,40,440)
F=corner['denominator']; L,U=corner['original_height']; L,U=-(-L//F),U//F
assert all(g['qmin']>isqrt(U) for g in corner['grids'])
assert len(corner['grids'])==16 and sum(g['columns'] for g in corner['grids'])==117003
for row,(m,unlabelled) in zip(corner['phases'],((168,131),(21,18)),strict=True):
    candidates=row['candidates']
    assert len({(c['state'],tuple(c['edge']),c['p'],c['q']) for c in candidates})==len(candidates)==m
    assert len({(c['p'],c['q']) for c in candidates})==unlabelled
    assert row['excluded'] and not row['original_divisors']
    for c in candidates:
        assert c['p']*c['q']==c['u'] and L<=c['u']<=U and c['p']<c['q']
        assert (c['gcd_p'],c['gcd_q'])==(1,1) and not c['actual_factor_division']
    w=next(w for w in phase['phases'][row['j']-1]['windows'] if w['key']==corner['key'])
    assert w['projected']==row['original_signed_addresses'] and w['refined']>0
    retired+=1
    remaining-=1
assert (retired,empty,remaining)==(114,40,438)
a=phase['open_control']
assert a['phase']==8 and a['key']==[55777,1] and a['e']==F*55777*a['u'] and 0<a['N_mod_e']<a['e']
print('PASS: 592 literal windows; 114 excluded, 40 empty, 438 open; distinct stock-labelled corner records and bare pairs')
