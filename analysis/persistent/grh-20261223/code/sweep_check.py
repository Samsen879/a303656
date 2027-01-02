"""Here: python3 -I -B -S code/sweep_check.py .work/baseline.csv .work/add8_0_4.csv"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import read,total

def compare(base,other):
    h,g,t,r=read(base); a,b,c,d=read(other)
    assert (h,g,r)==(a,b,d)
    assert t.keys()==c.keys()
    for k,(n,x,y) in t.items():
        m,l,u=c[k]
        assert m==n and l<=y and x<=u,(k,n,x,y,m,l,u)
    print('exact group sizes, diagonal and intersections',len(t),'cells',total(t)[0],'ordered')
    print('old width',float(total(t)[2]-total(t)[1]),'sweep',float(total(c)[2]-total(c)[1]))
if __name__=='__main__':compare(*sys.argv[1:])
