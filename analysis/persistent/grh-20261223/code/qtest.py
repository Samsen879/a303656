"""Here: bash code/qjoin.sh test"""
from pathlib import Path
from random import Random
import subprocess
def test():
    rng=Random(2515)
    combos=edges=empty=0
    for tt in range(6):
        n=18
        a=2*rng.randrange(50,1500)
        starts=[0,2,4,7,9,10,16,17,18]
        bounds=[(a+2*x,a+2*y) for x,y in zip(starts,starts[1:])]
        L=len(bounds)
        rows=[f'{n} {L} 255']+[f'{x} {y}'for x,y in bounds]
        mat=[[0]*L for x in range(L)]
        for i,(b,c) in enumerate(bounds):
            for x in range(b,c,2):
                v=[rng.randrange(1<<45) for _ in range(128)]
                rows.append(' '.join(map(str,[x,i,*v])))
                for j,(e,f) in enumerate(bounds):
                    if i==j:continue
                    for k,r in enumerate(v):
                        w=2*k+1
                        combos+=1
                        if e*w%(x+2)==0 or f*w%x==0:edges+=1
                        hi=f*w//x
                        # direct search, including both integer endpoints if present
                        if not any(e*w<(x+2)*z and x*z<f*w for z in range(1,hi+1,2)):
                            mat[i][j]+=r
                            empty+=1
        txt=subprocess.check_output(['.work/qmatrix'],input=('\n'.join(rows)+'\n').encode())
        assert mat==[list(map(int,l.split())) for l in txt.splitlines()]
    assert empty>0 and edges>0
    print('supports',combos,'endpoint',edges,'no partner',empty,'PASS')
