"""Verify pins and receipts, then rerun the cross-gauge and K9 join controls."""
from hashlib import sha1,sha256
from pathlib import Path
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent


def require(ok,message):
    if not ok:
        raise SystemExit(message)


def get(name):
    return (ROOT/name).read_bytes()


def main():
    manifest,source,scope=(json.loads(get(n)) for n in ('manifest.json','source-map.json','scope.json'))
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()}
    require(files=={*manifest['sha256'],'manifest.json'},'bundle coverage')
    for path,want in manifest['sha256'].items():
        require(sha256(get(path)).hexdigest()==want,path)
    for row in source['sources']:
        data=get(row['file'])
        require(sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==row['blob'],row['file'])
    for name in manifest['runs']:
        base='receipts/'+name
        record=json.loads(get(base+'.json'))
        require(record['exit_code']==0 and record['wall_seconds']>=0,name)
        for stream in ('stdout','stderr'):
            require(sha256(get(base+'.'+stream)).hexdigest()==record[stream+'_sha256'],name)
    for name,relative,path in (('cross','.','cross.py'),('1040-join','sources/1040','k9_join.py')):
        output=subprocess.check_output([sys.executable,'-I','-S','-B',path],cwd=ROOT/relative)
        require(output==get(f'receipts/{name}.stdout'),name)
    cross=json.loads(get('receipts/cross.stdout'))
    require(scope['parents']==cross['parents'] and scope['countercontrols']==cross['crossings'],'parent and countercontrol data')
    require(scope['k9']['p15']['probes']==cross['controls1035'],'two p15 points')
    require(scope['k9']['total_p14']==scope['k9']['keys_p14']*scope['k9']['each_p14']==21*11**40,'K9 sum')
    expected=[(p['physical_sha256'],p['ranks'],p['children']) for p in cross['controls1035']]
    found=[]
    for line in get('receipts/1035.stdout').decode().splitlines():
        if line.startswith('JET'):
            continue
        h,r,a,n=line.split()
        found.append((h,[int(r),int(a)],int(n)))
    require(found==expected,'pinned #1035 vs independent')
    for i in (4,8,9):
        path=f'sources/{1035 if i==4 else 1040}/k9{i}_low14.out'
        line=next(s for s in get(path).decode().splitlines() if s.startswith('TOTAL14'))
        require(int(line.split()[2])==scope['k9']['each_p14'],path)
    print(f"PASS: {len(source['sources'])} fixed Git blobs; {len(manifest['runs'])} execution receipts")
    print('Shared 32 rows, distinct gauge row, physical seed and free slots; K9 only at p14')
    print('p15 two points: 27/28 -> 0, 27/27 -> 161051')


if __name__=='__main__':
    main()
