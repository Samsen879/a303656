"""Here after shard.sh: python3 -I -B -S code/shard.py .work low 512 1024 10 3 >.work/low512_1024_10_11.csv"""
import csv,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fold import keyG,keyO,decode,finish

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
if __name__=='__main__':merged(Path(sys.argv[1]),sys.argv[2],*map(int,sys.argv[3:]))
