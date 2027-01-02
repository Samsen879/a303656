"""Here: python3 -I -B -S code/missingq.py 200000. Floating diagnostic only."""
import sys,math
from bisect import bisect_right
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rising import cuts
def trial(n):
    table=[0.]*(n+1)
    rate=[i/64 for i in range(0,39)]
    sums=[0.]*len(rate)
    costs=[0.]*32
    stops=[101,251,401,601,1009,2003,4001,5003,10007,20011,40009,100003]
    for p in range(3,n+1,2):
        if table[p]:continue
        if p*p<=n:
            for j in range(p*p,n+1,2*p):table[j]=1
        if p>97:
            a=math.log(2*p/.000084**2)
            o,i=min((x-r*a,j) for j,(r,x) in enumerate(zip(rate,sums)))
            val=math.exp(o)*.5001/p**2
            costs[bisect_right(cuts,p)-1]+=val
            if p in stops:print(p,rate[i],'%12.5g'%val)
        z=4/3 if p<=31 else 2
        for i,r in enumerate(rate):
            u=p**(r-1)
            v=p**(r/2-1.5)
            sums[i]+=math.log((1+z*v/(1-v))**2+z*u/((1-u)*(1-v)**2))
    print(sum(costs),*(round(x*10**6) for x in costs if x))
if __name__=='__main__':trial(int(sys.argv[1]))
