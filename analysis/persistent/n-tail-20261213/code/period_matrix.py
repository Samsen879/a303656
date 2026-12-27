#!/usr/bin/env python3
"""Here: python3 -I -B -S code/period_matrix.py"""
from math import lcm
from random import Random

def odd(N=3):
    mods=[3**(N-i)*5**i for i in range(N+1)]
    cells=[(q,i) for q in mods for i in range(q)]
    perms=[tuple((q,x%q) for q in mods) for x in range(lcm(*mods))]
    r=Random(303656)
    for t in range(4000):
        U=r.sample(perms,min(len(perms),100))
        chosen=set(r.sample(cells,len(cells)//2))
        G={a:{} for a in chosen}
        for x,X in enumerate(U):
            L=[a for a in X if a in chosen]
            if len(L)==2:
                a,b=L;G[a][b]=G[b][a]=perms.index(X)
        P={}
        for a in G:
            if a in P:continue
            P[a]=[a];Q=[a]
            for x in Q:
                for y in G[x]:
                    if y not in P:
                        P[y]=P[x]+[y];Q.append(y)
                    elif (len(P[x])-len(P[y]))%2==0:
                        path=P[x]+P[y][::-1]
                        while len(path)>2 and path[1]==path[-2]:path=path[1:-1]
                        rows=path[:-1]
                        cols=[G[u][v] for u,v in zip(path,path[1:])]
                        return rows,cols
    return None

if __name__=='__main__':
    print(odd(2));print(odd(3))
