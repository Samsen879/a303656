"""Here after shard.sh: python3 -I -B -S code/shard.py .work low 512 1024 10 3 >.work/low512_1024_10_11.csv"""
import csv,sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fold import keyG,keyO,decode,finish

def stats(root,prefix,s,d):
    labels=0;wall=cpu=D(0);mem=0
    for v in range(d):
        rec=(root/f'{prefix}_part{v}of{d}.log').read_text().split()
        assert rec[::2][:6]==['slice','labels','unique','items','wall','cpu'] and rec[1]==str(s)
        assert rec[12:14]==['peak','KiB'] and len(rec)==15
        labels+=int(rec[3]);wall+=D(rec[9]);cpu+=D(rec[11]);mem=max(mem,int(rec[14]))
    print(prefix,'parts',d,'labels',labels,'sum wall',wall,'sum cpu',cpu,'max KiB',mem)
def merged(root,mode,i,j,s,d):
    assert 2<=d<=256 and 2<=s<16 and mode in ('low','sign')
    name='low' if mode=='low' else 'fused'
    prefix=f'{mode}{i}_{j}_{s}_{s+1}'
    rows=[[],[]];tot=set()
    for v in range(d):
        file=root/f'{prefix}_part{v}of{d}.csv'
        with file.open() as f:
            it=csv.reader(f)
            assert next(it)==[name,*map(str,(i,j,s,s+1,v,d))]
            key,n=next(it)
            assert key=='full' and int(n)>0
            tot.add(int(n))
            A,B=decode(it,s,True)
            finish(it)
            rows[0].append(A);rows[1].append(B)
    assert tot=={sum(row['new'] for row in rows[0])}
    def merge(keys,table,peaks):
        return [s]+[(max if key in peaks else sum)(row[key] for row in table) for key in keys[1:]]
    gr=merge(keyG,rows[0],{'peak','unique'})
    ori=merge(keyO,rows[1],{'peak','maxitems'})
    print(name,i,j,s,s+1,sep=',')
    print('gram',*gr,sep=',')
    print('orient',*ori,sep=',')
if __name__=='__main__':
    args=sys.argv[1:];logs=args[0]=='stats'
    if logs:args.pop(0)
    root,mode=args[:2];i,j,s,d=map(int,args[2:])
    if logs:stats(Path(root),f'{mode}{i}_{j}_{s}_{s+1}',s,d)
    else:merged(Path(root),mode,i,j,s,d)
