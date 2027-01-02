"""HEURISTIC. Here: python3 -I -B -S code/gridreport.py | cmp - code/receipts/gridreport.txt"""
from decimal import Decimal as D
from pathlib import Path
r=Path('code/receipts')
dat={}
lines=(r/'pairgrid.txt').read_text().splitlines()
assert lines[-1]=='PASS'
for line in lines:
    t=line.split()
    if t[0]!='row' or not t[1].isdigit():continue
    a,b,i,c,n=map(int,t[1:6])
    dat[a,b,i,c,t[6]]=list(map(D,t[7:]))
def get(x,i=0,a=1,b=99999989,c=4095):
    return dat[a,b,i,c,x]
def num(x):
    q=x.quantize(D('.000000000001'))
    return str(format(q,'f')).lstrip('0')
def table(x):print('|'+ '|'.join(map(str,x))+'|')
print('|代码 $j$|parity|只限类型|另读真阶|另读短方向|短方向的 SE|短方向开根|')
print('|---:|---|---:|---:|---:|---:|---:|')
for i in (0,1,2):
    for c in ('00','01','10','11'):
        a,b,d=[get(k+c,i) for k in ('par','ord','loc')]
        assert a[0]>=b[0]>=d[0]>=d[3] and a[3]==b[3]==d[3]
        table([i,c,*map(num,[a[0],b[0],d[0],d[1],d[2]])])
print('')
print('|$q$ 左开|右闭|10 真阶|10 短方向|其中对角|短方向的 SE|')
print('|---:|---:|---:|---:|---:|---:|')
cuts=[1,97,997,9973,99991,99999989]
total=D(0)
for a,b in zip(cuts,cuts[1:]):
    d=get('loc10',0,a,b);u=get('ord10',0,a,b)
    total+=d[0]
    table([a,b,*map(num,[u[0],d[0],d[3],d[1]])])
assert abs(total-get('loc10')[0])<D('1e-15')
print('')
print('10 局部方向对角占比约 %.4f%%。'%(get('loc10')[3]/total*100))
gap=get('raw')[3]-get('ax')[3]
floor=D(319819977405-4242605373)*D('1e-18')
assert floor>gap*D('5.64')
print('原对角与轴向对角的样本差为 %s，低段真值下界为 %s。'%(gap,floor))
print('')
print('|$C$ 上限|10 真阶|10 短方向|其中对角|')
print('|---:|---:|---:|---:|')
for k in [1,31,511,4095]:
    table([k,*map(num,[get('ord10',c=k)[0],get('loc10',c=k)[0],get('loc10',c=k)[3]])])
