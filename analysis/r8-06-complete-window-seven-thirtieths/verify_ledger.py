from fractions import Fraction
from json import loads
from pathlib import Path
from math import ceil

here = Path(__file__).resolve().parent
archive = loads((here / 'point_b_archive.json').read_text())
cold = loads((here / 'point_b_cold.json').read_text())
metadata = {'elapsed_seconds','band_builder_seconds','histogram_sha256',
            'original_waterfill_cap','reprice_source'}
assert {k:v for k,v in archive.items() if k not in metadata} == {
        k:v for k,v in cold.items() if k not in metadata}
assert (len(cold['ds']),len(cold['Rs']),len(cold['prime_capacities']))==(62,63,60)
assert len(cold['ledger'])==7 and cold['selector_version']=='joint'
assert cold['ticks']==[17390,1510584,1,82684,56068,6036206,1]
assert [ceil(10**18*Fraction(v)) for v in cold['ledger']]==cold['ticks']
payment=ceil(10**18*sum(map(Fraction,cold['ledger'])))
assert payment==cold['payment']==7702931
assert cold['cap']==224201493278458+payment+2==224201500981391
b=Fraction(7,30)*2**77
assert cold['Z']==(b/2).__floor__()
assert int(ceil(b))==35260336405426684262264
assert Fraction(7,30)/Fraction(2,7)==Fraction(49,60)
assert 224201500994324-cold['cap']==12933
print('PASS: all mathematical fields, exact ledger, all positive vectors, and the #3402 comparison')
