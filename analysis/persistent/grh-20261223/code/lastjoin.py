"""Here: python3 -I -B -S code/lastjoin.py 4064 4096 34"""
from pathlib import Path
from hashlib import sha256
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fold import check,load
def main(a,b,start):
    assert 2048<=a<b<=4096 and b-a<=32 and start in (33,34)
    d=Path('.work')
    old=d/f'fold{a}_{b}.csv'
    r=old.read_text().splitlines()
    head=r[:1+2*(b-a)+start]
    assert len(head)==1+2*(b-a)+start and head[0]==f'range,{a},{b},8,1'
    assert head[-1].startswith('gram,'+str(start-1)+',')
    for s in range(start,35):
        l,=(d/f'lasttop_{a}_{b}_{s}.csv').read_text().splitlines()
        assert l.startswith('gram,'+str(s)+',')
        head.append(l)
    total=sum(int(k.split(',')[-1]) for k in head if k.startswith('block,'))
    head.append('done,'+str(total))
    assert r==head[:len(r)]
    for i in range(a,b):
        f=d/f'lo{i}.pack'
        assert f.is_file()
    out=d/f'joined{a}_{b}.csv'
    out.write_text('\n'.join(head)+'\n')
    out.with_suffix('.sha256').write_text(''.join(
       sha256(f.read_bytes()).hexdigest()+'  '+str(f)+'\n'
       for f in (d/f'lo{i}.pack' for i in range(a,b))))
    check(out)
    print('independent tail',start,'through 34',load(out)[3][34])
if __name__=='__main__':main(*map(int,sys.argv[1:]))
