#!/usr/bin/env python3
"""Exact abstract-group audit for the degree216*27^R hierarchy.
This verifies finite group combinatorics, not field degrees by numerical inference.
"""
from itertools import product
from collections import Counter
from fractions import Fraction as F
import json

def category(R,g):
 u,a,b,eps_i,eps_5=g
 if eps_i==1:return 'outside'
 if u%3==2 and eps_5==1:return 'Q'
 if u%3==1 and b%3:return 'C'
 hit=[]
 for j in range(R+1):
  n=3**(j+2)
  if u%n==1 and a%3**j==0 and b%n in (n//3,2*n//3):hit.append('F'+str(j))
 assert len(hit)<=1
 return hit[0] if hit else 'outside'

results=[]
for R in range(3):
 m=3**R;n=3**(R+2);counts=Counter()
 assert len({pow(2,k,n) for k in range(2*3**(R+1))})==2*3**(R+1)
 for g in product((u for u in range(n) if u%3),range(m),range(n),(-1,1),(-1,1)):
  u,a,b,i,f=g;c=category(R,g);counts[c]+=1
  # Conjugation by a-translation, b-translation, and cyclotomic generator2.
  assert category(R,(u,(a+1-u)%m,b,i,f))==c
  assert category(R,(u,a,(b+1-u)%n,i,f))==c
  assert category(R,(u,2*a%m,2*b%n,i,f))==c
 degree=216*27**R
 assert sum(counts.values())==degree
 assert counts['Q']==degree//8 and counts['C']==degree//6
 for j in range(R+1):assert counts['F'+str(j)]==4*27**(R-j)
 inside=degree-counts['outside']
 assert F(inside,degree)==F(97,312)-F(1,1404*27**R)
 results.append({'R':R,'degree':degree,'inside':inside,'counts':dict(counts)})
print(json.dumps(results,indent=2))
