"""Here: python3 -I -B -S code/ordgroups.py 8 >.work/ordcap_8.in"""
from pathlib import Path
import sys
from math import ceil
from bisect import bisect_right
sys.path.insert(0,str(Path(__file__).resolve().parent))
from wide import cuts
import siftranges as h
S=h.S=1<<272
ranges=[*cuts,*(1<<i for i in (44,48,52,56,60,64,72,80,88,96,112,128,144,160,192,224,256))]
levels=[0,18,24,30,32,34,36,37,38,39,40,42,44,46,48,50,52,54,56,60,64,68,72,76,
        *range(80,257,4),*range(264,385,8),*range(400,513,16),*range(544,1025,32),
        *range(1088,2049,64)]
def gen(u,test):
    assert u in (4,8,16,32)
    lim=521 if test else 1<<24
    J=[0,3,6,10,12,18,24,32] if test else levels
    F=bytearray(lim+1)
    seq=[];groups={};cnt=0
    for q in range(3,lim+1,2):
        if F[q]:continue
        if q*q<=lim:F[q*q::2*q]=bytes([1])*len(range(q*q,lim+1,2*q))
        k=bisect_right(ranges,q)-1
        b=(q**u).bit_length()
        cnt+=1
        if q<=251:
            seq.append((k,b,q,0,0))
            continue
        s=groups.setdefault((k,b),[0,0,0])
        s[0]+=(2*S+q-1)//q
        s[1]=max(s[1],(S+q-1)//q)
        s[2]+=(S+q*q-1)//(q*q)
    seq.extend((g,b,*a) for (g,b),a in groups.items())
    if not test:
        assert cnt==1077870
        for k in range(24,256):
            for j in range(4):
                g=bisect_right(ranges,1<<k)-1
                seq.append((g,u*k+(j+1)*u//4,*(ceil(x*S) for x in h.quarter(k,j))))
    assert seq==sorted(seq,key=lambda a:a[:2])
    ng=seq[-1][0]+1
    print(int(test),u,len(J),len(seq),ng,S,cnt)
    print(*J)
    print(*ranges[:ng+1])
    for x in seq:print(*x)
if __name__=='__main__':gen(int(sys.argv[1]),sys.argv[2:]==['test'])
