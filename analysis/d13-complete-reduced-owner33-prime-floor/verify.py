#!/usr/bin/env python3
"""Exact original reduced owner-33 stock, complete products and two transfers."""
from hashlib import sha256
from math import gcd,isqrt
from subprocess import run
from sys import argv

top=(3**4104+1)*(3**72+1)
bottom=(3**1368+1)*(3**216+1)*34226703361
M,rem=divmod(top,bottom)
assert rem==0 and M.bit_length()==4074
encoded=format(M,"x")
assert sha256(encoded.encode()).hexdigest()=="9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878"
assert pow(3,8208,M)==1 and all(gcd(pow(3,8208//p,M)-1,M)==1 for p in (2,3,19))
floor0,step=296728550909,16416
first=1+step*((floor0-1+step-1)//step)
last=1+step*((800000000000-1)//step)
cut=isqrt(629284043240904691815553)
middle=1+step*((cut-1)//step)
assert (first,middle,last,cut)==(296728557121,793274242177,799999992289,793274254744)
assert (middle-first)//step+1==30247667 and (last-middle)//step==409707
assert (last-first)//step+1==30657374
newfloor=last+step
assert newfloor==800000008705 and cut<newfloor

data=run([argv[1]],input=encoded+"\n",text=True,capture_output=True,check=True).stdout
rev,one,two,pre=data.splitlines()
assert rev=="reverse head lanes 15897422010466450082 1805324764873362910 16097981214441194321 8323249477916311974"
assert one=="head 30247667 4586758726558671415 1"
assert two=="tail 409707 8533915348324933888 1"
tag,k,low64,unit=pre.split()
assert (tag,int(k),int(low64),unit)==("prefix",18075569,8995553345836124442,"1")
assert int(k)==(first-(1+step))//step and int(k)+30657374==48732943
print(data,end="")
p3=55432752090077377
E_U=6182504721181719864649965336131991909024182184542026695705
cap=E_U//(p3*newfloor*floor0**2)
assert cap==1583395<1588372
print("Owner-33 prime floor",newfloor,"exceeds pair square-root cap",cut)
print("Original p3-only triple ceiling with any owner-33 occurrence:",cap)
