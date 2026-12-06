#!/usr/bin/env python3
"""Compare independently generated specifications and complete outcomes."""
from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
first=json.loads((p/'cutoff2539_mitm_result.json').read_text())
second=json.loads((p/'cutoff2539_reverse_result.json').read_text())
a=json.loads((p/'cutoff2539_prepare.json').read_text())
b=json.loads((p/'cutoff2539_reverse_prepare.json').read_text())
assert not first['benchmark'] and not second['benchmark']
assert first['checked']==second['count']==19004448636
assert second['join_layers']==[37315427,18967119545,13664]
assert first['surviving_t']==second['surviving_t']==[0]
assert (a['M'],a['t_min'],a['t_max'])==(b['M'],b['t_min'],b['t_max'])
assert (a['left_modulus'],a['right_modulus'])==(b['inner_modulus'],b['outer_modulus'])
assert (a['left_count'],a['right_count'])==(b['inner_count'],b['outer_count'])
# Compare only after both independently generated arrays and full runs exist.
if (p/'cutoff2539_B.bin').exists() and (p/'cutoff2539_reverse_outer.bin').exists():
 def digest(name):return hashlib.sha256((p/name).read_bytes()).hexdigest()
 assert digest('cutoff2539_B.bin')==digest('cutoff2539_reverse_outer.bin')
print('DUAL OUTPUT CHECK PASS:2539 frozen complete-run outputs agree on unique N0; rerun both cores separately to repeat the enumeration')
