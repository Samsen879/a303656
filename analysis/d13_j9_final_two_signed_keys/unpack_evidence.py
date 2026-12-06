"""Recover only the named original plain native JSON receipts."""
from base64 import b85decode
from hashlib import sha256
from json import loads
from pathlib import Path
from zlib import decompress

root=Path(__file__).resolve().parent
table=loads((root/'transport.json').read_bytes())
assert set(table)=={'count_17_17.json','receipt_17_17.json','terminal_checkpoint_1_1.json','receipt.json'}
for name,rec in sorted(table.items()):
    pieces=rec['parts']
    assert pieces==[f'{name}.b85.{i+1}' for i in range(len(pieces))]
    payload=b''.join(b''.join((root/x).read_bytes().split()) for x in pieces)
    raw=decompress(b85decode(payload))
    assert len(raw)==rec['bytes'] and sha256(raw).hexdigest()==rec['sha256']
    dest=root/name
    if dest.exists():
        if dest.read_bytes()!=raw: raise SystemExit(f'wrong preexisting bytes: {name}')
    else:
        with dest.open('xb') as f: f.write(raw)
    print('restored exact plain JSON',name,rec['sha256'])
