"""Instrument the independently frozen #1106 p14 driver to emit old identities."""
import base64
from hashlib import sha1
import json
from pathlib import Path
import zlib

path=Path(__file__).resolve().parent/'inputs/k5five.py'
f=path.read_bytes()
pins=json.loads((path.parent.parent/'source-map.json').read_text())
row=next(x for x in pins if x['file']=='inputs/k5five.py')
assert sha1(b'blob '+str(len(f)).encode()+b'\0'+f).hexdigest()==row['blob']
s=f.decode()
needle='    led14.append((anc,q0,h,len(parts),sum(k for q,c,k in chart),'
assert s.count(needle)==1
s=s.replace(needle,'''    kept[h]=[q for q,c,k in chart if k>0]
'''+needle)
needle='env={"GROUP":g,"original":original}'
assert s.count(needle)==1
s=s.replace(needle,'env={"GROUP":g,"original":original,"kept":kept}')
# Keep the collector in the exact globals mapping of the nested generator.
needle='z={"batch":batch,"original":ra["original"]}'
assert s.count(needle)==1
s=s.replace(needle,'z={"batch":batch,"original":ra["original"],"kept":kept}')
src={'kept':{}}
exec(compile(s,str(path),'exec'),src)
assert len(src['kept'])==211
b=json.dumps(src['kept'],separators=(',',':'),sort_keys=True).encode()
print('BLOCKS64',base64.b64encode(zlib.compress(b)).decode())
