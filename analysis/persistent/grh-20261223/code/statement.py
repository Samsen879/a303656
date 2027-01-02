"""Here: python3 -I -B -S code/statement.py | cmp - code/receipts/statement.txt"""
from fractions import Fraction as F
from pathlib import Path
import re

def fields(path):
    return [line.split() for line in Path(path).read_text().splitlines()]

def read_row(markdown, prefix):
    line, = [s for s in markdown.splitlines() if s.startswith('|' + prefix + '|')]
    return line.split('|')[2:-1]

def verified(key):
    head, *lines, end = fields('code/receipts/mixcheck' + key + '.txt')
    assert head[:5] == ['prefix', key.split('_')[0], 'high', '8146564760', 'slices']
    assert end == ['PASS'] and len(lines) == 16
    assert (not head[5:] and key.endswith('cut')) or '-'.join(head[5:]) == key.split('_')[-1]
    tab = {}
    for a, c, b, m, d, n, e, free, f, u, slack in lines:
        assert (a, b, d, e, f, u) == ('col', 'm', 'plans', 'x1e12', 'slack', 'x1e18')
        assert int(n) >= 1 and int(free) > 0 and int(slack) >= 1
        tab[int(c), int(m)] = F(int(free), 10**12), int(slack)
    assert len(tab) == 16
    return tab

doc = Path('REPORT.md').read_text()
assert doc[doc.index('=== RESULT CARD ==='):] in Path('CLAIMS.md').read_text()
assumption, = [l for l in doc.splitlines() if l.startswith('> 对每个正整数三元组')]
for f in ('SPLIT', 'MIXPLAN', 'CONE', 'TOPCUT', 'ORDERGRID', 'GRH', 'ENVELOPE'):
    assert assumption in Path(f + '.md').read_text().splitlines()
print('GRH and card agree')
bands = [(int(t[0]), int(t[3])) for t in fields('code/receipts/gapcover.txt')
         if len(t) == 9 and all(x.isnumeric() for x in t)]
assert len(bands) == 12 and bands == list(zip(
    map(int, read_row(doc,'分界')), map(int,read_row(doc,'$1000z$')),strict=True))
assert bands[0][0] == 256 and all(v > 0 for j, v in bands)
assert all(x[0] < y[0] for x,y in zip(bands,bands[1:]))
print('z', *[v for j,v in bands])
current=doc
assert doc.count("$$")%2==0
for stem in ("CORRECTION","TRIANGLE47","SCALEDCHAIN","INDEXHOLDER","DESCENDCOST","COMMONHEIGHT","BRIDGETOP","FULLMASS","TRIANGLE88","WORDPAIRS"):
    checkdoc=Path(stem+".md").read_text()
    assert assumption in checkdoc.splitlines() and checkdoc.count("$$")%2==0
# The historical numbers are arithmetic inputs for the revised calculation.
# No unscaled analytic inequality is inferred from those checks.
doc = Path("ARCHIVE3507.md").read_text()
assert '数值归约已撤回' in doc and assumption in doc.splitlines()
assert read_row(current,'分界')==read_row(doc,'分界')
assert read_row(current,'$1000z$')==read_row(doc,'$1000z$')
early = verified('12_cut')
uniform, = re.findall(r'\\le (\.\d+) \.\\qquad\}\s*\\tag\{2664\}',doc)
assert F(uniform) == min(early[c,0][0] for c in range(4))
for c in range(4):
    a, b = read_row(doc,format(c,'02b'))
    assert (F(a),int(b)) == early[c,0]
    print('c',format(c,'02b'),'m 0 upper paid x1e18',
          int((F(1,5)-F(a))*10**18)-int(b),'slack x1e18',b)
rows = [s.split('|')[1:-1] for s in doc.splitlines() if s.startswith('|') and '_cut' in s and '，$m=' in s]
for endpoint, tag, *vals in rows:
    key, mode = tag.split('，')
    assert mode in ('$m=0$', '$m=1$', '$m=2$', '$m=3$')
    assert endpoint == ('$2^{41}$' if key.endswith('cut') else r'$9\cdot2^{40}$')
    prices=verified(key)
    assert list(map(F,vals)) == [prices[c,int(mode[3])][0] for c in range(4)]
assert len(rows)>=3
env = Path('ENVELOPE.md').read_text()
etab=[list(map(int,l[1:-1].split('|'))) for l in env.splitlines()
      if l.startswith('|') and l[1].isdigit() and l.count('|')==9]
assert etab==[list(map(int,l)) for l in fields('code/receipts/envelope.txt')[3:33]]
assert sum(r[4]>0 for r in etab)==27
ej={r[0]:F(r[4],10**5) for r in etab}
assert all(ej[j]==F(b) for j,b in [(512,'.183'),(1024,'.202'),(65536,'.2341')])
step,=re.findall(r'\\le (\.\d+) \.\s*\\quad\}\s*\\tag\{2743a\}',doc)
t=F(uniform)+F('.000192225784')-F('.000057489457350')-F('.000061484')-F('.000037002502')
assert F(step)==F('.101304189611')<t and F('.101285807258')<t-F('.000018382353')
print('threshold',uniform,'step',step,'rows',len(rows))
new=verified('14_cut')
num,=re.findall(r'\\le (\.\d+) \.\\quad\}\s*\\tag\{2998\}',doc)
base=min(new[c,0][0]for c in range(4))
assert base==F('.101393877320') and min(new[c,0][1]for c in range(4))==35757
assert F(num)==F('.101430127144')<base+t-F(uniform)==F('.101430127144650')
sa=fields('code/receipts/stairaudit14.txt')
assert sa[-1]==['PASS'] and len(sa)==8
assert all(row[:6]==['col','plans','allowance','x1e12','margin','x1e18'] and int(row[-1])>0 for row in sa[1:5])
assert [int(row[6]) for row in sa[1:5]]==list(range(4))
adj=min(F(int(row[-2]),10**12)for row in sa[1:5])
free=adj+t-F(uniform)-F('.000018382353')-F(5,4096*255)-F('.0000544')-F('.000006')
assert int(free*10**15)==int(sa[-2][-2])==101319930399571
assert free-F('.000000106')>F('.101319824399')==F('.101320746899')-F('.000001845')/2
print('14_cut',num,'stair x1e15',sa[-2][-2])
latest = verified('15_cut')
num, = re.findall(r'\\le (\.\d+) \.\\quad\}\s*\\tag\{3337\}', doc)
base = min(latest[c,0][0] for c in range(4))
assert [latest[c,0][1] for c in range(4)] == [207618,264884,954910,672400]
assert base == F('.101437262382') and F(num) == F('.101473512206')
paid = F(6,2**44) + sum(F(1,2**i) for i in (55,79,48,54,60))
assert F(num) + paid < base + t - F(uniform) == F('.101473512206650')
sa = fields('code/receipts/stairaudit15.txt')
assert sa[-1] == ['PASS'] and len(sa)==8
stair = Path('STAIRCREDIT.md').read_text().split('## 6. 加入第 14 片签名')[1].split('## 7.')[0]
for c,row in enumerate(sa[1:5]):
    a,b = read_row(stair,format(c,'02b'))
    assert row[:6]==['col','plans','allowance','x1e12','margin','x1e18']
    assert list(map(int,row[6:])) == [c,2,F(a)*10**12,int(b)] and int(b)>0
adj = min(F(int(row[-2]),10**12) for row in sa[1:5])
free = adj+t-F(uniform)-F('.000018382353')-F(5,4096*255)-F('.0000544')-F('.000006')
assert int(free*10**15)==int(sa[-2][-2])==101363303428571 < free*10**15
base,refund = re.findall(r'\\longmapsto\\ (\.\d+)',stair)
assert free-F('.000000106')>F(base)==F('.101363197428')==F(refund)-F('.000001845')/2
print('15_cut',num,'stair x1e15',sa[-2][-2],'base',base,'refund',refund)
latest = verified('16_cut')
num, = re.findall(r'\\le (\.\d+) \.\\quad\}\s*\\tag\{3507\}', doc)
base = min(latest[c,0][0] for c in range(4))
assert [latest[c,0][1] for c in range(4)] == [197302,301721,773357,433574]
assert base == F('.101459245515') and F(num) == F('.101495495339')
paid = F(6,2**44) + sum(F(1,2**i) for i in (55,79,48,54,60))
assert F(num) + paid < base + t - F(uniform) == F('.101495495339650')
sa = fields('code/receipts/stairaudit16.txt')
assert sa[-1] == ['PASS'] and len(sa)==8
stair = Path('STAIRCREDIT.md').read_text().split('## 7. 加入第 15 片签名')[1]
for c,row in enumerate(sa[1:5]):
    a,b = read_row(stair,format(c,'02b'))
    assert row[:6]==['col','plans','allowance','x1e12','margin','x1e18']
    assert list(map(int,row[6:])) == [c,2,F(a)*10**12,int(b)] and int(b)>0
adj = min(F(int(row[-2]),10**12) for row in sa[1:5])
free = adj+t-F(uniform)-F('.000018382353')-F(5,4096*255)-F('.0000544')-F('.000006')
assert int(free*10**15)==int(sa[-2][-2])==101385282522571 < free*10**15
base,refund = re.findall(r'\\longmapsto\\ (\.\d+)',stair)
assert free-F('.000000106')>F(base)==F('.101385176522')==F(refund)-F('.000001845')/2
print('16_cut',num,'stair x1e15',sa[-2][-2],'base',base,'refund',refund)
assert free-F('.000000106')-F(base)>F(571,10**15)>F(1,2**800)
tri = fields("code/receipts/triangle47.txt")
assert tri[2]==["theta","99/100","PASS"] and tri[-1][-1]=="PASS"
assert F(99,100)*max(F(int(a),10**9)/F(y) for a,y in
                zip(tri[1][-4:],(".506",".35056","3.141","2.221"),strict=True))<1
cert=fields("code/receipts/scaledchain.txt")
assert cert[-1]==['PASS','20','strict','comparisons']
row, = [r for r in cert if r[0]=='990/1000']
lim, = re.findall(r'\\le (\.\d+) \.\\quad\}\s*\\tag\{3682\}', current)
assert F(lim)==F('.101182810893')==F(int(row[-1]),10**12)
slacks=[]
for i in range(4):
    c=format(i,'02b')
    value,gap=read_row(current,c)
    assert F(value)==F(int(row[2+i]),10**12) and int(gap)==int(row[7+i])
    slacks.append(F(int(gap),10**18)+F(value)-F(lim))
assert min(slacks)==F(747039,10**18)>F(650,10**15)>paid
assert "(3682)" in current and "CORRECTION" in current
cutlim, = re.findall(r'\\le (\.\d+) \.\\quad\}\s*\\tag\{3750\}', current)
assert lim==cutlim
assert sum(F(1,2**a) for a in (47,62,60,51))<F(1,2**46)
cutcost=F(1,2**42)+F(1,2**46)
assert cutcost<F(242,10**15)<min(slacks)
brows=fields("code/receipts/bridgetop.txt")
first_cut=brows[brows.index(next(r for r in brows if r[:2]==['s','peak_b']))+1]
assert first_cut[:3]==['0','180','174'] and F(first_cut[-1])<F('.947168')
assert "tag{3690}" in Path('PACKETWIDTH.md').read_text()
assert "(3690)" in Path('COMMONHEIGHT.md').read_text()
assert "另设 REPORT §§3.1.1–3.1.4" in current
print('after cuts',cutlim,'slack floor x1e18',int(10**18*(min(slacks)-cutcost)))
print('corrected',lim,'slack x1e18',int(10**18*min(slacks)))
full=fields("code/receipts/fullmass.txt")
assert full[-1]==["PASS"] and full[-2][0:4]==["common","sufficient","grid","x1e12"]
fulllim, = re.findall(r'\\le (\.\d+) \.\\quad\}\s*\\tag\{3900\}', current)
new=F(fulllim)
assert F(lim)<new==F('.101611277229')==F(int(full[-2][-1]),10**12)
assert r"\min a_c>"+fulllim+"$" in current
ss=[]
for i,(c,cash,norm,limit,margin) in enumerate(full[-6:-2]):
    assert c==format(i,'02b')
    value,gap=read_row(current,c+' full')
    assert F(value)==F(int(limit),10**12) and int(gap)==int(margin)
    # Also check the value using the two rounded ceilings, separately.
    ss.append(F(1,5)-new-F(int(cash)+int(norm),10**18))
    assert ss[-1]>=F(int(gap)-2,10**18)+F(value)-new
assert min(ss)==ss[2]>=F(423356,10**18)>cutcost
assert F(int(full[-3][-1]),10**18)<cutcost<ss[3]
assert F('.010589738948466307')>new*new
print('full',fulllim,'rounded slack net floor x1e18',int(10**18*(min(ss)-cutcost)))
pairlim, = re.findall(r'\\le (\.\d+) \.\\quad\}\s*\\tag\{4100\}', current)
assert pairlim==fulllim and r'\max(F_0^\#,F_1^\#)-L_j(C)-J_p' in current.split('=== RESULT CARD ===')[0]
assert assumption in Path('COMMONPAIR.md').read_text().splitlines()
assert assumption in Path('ZEROBAND.md').read_text().splitlines()
assert F(2,2**64)+F(1,2**75)+F(1,2**63)<F(1,2**60)
total=cutcost+F(1,2**60)
assert total<F(242000,10**18)
assert min(ss)-total>F(181770,10**18)
pdata=Path('code/receipts/commonpair.txt').read_text().splitlines()
assert sum(line.endswith('integer tail checks 24') for line in pdata)==1
assert pdata[-1]=='(3964) groups 20 atoms 4612 true smooth projections 19794 direct line counts 15850'
assert F(2,2**64)+sum(F(1,2**i) for i in (75,63,70,100))<F(1,2**60)
print('common-index cut',pairlim,'rounded slack net floor x1e18',int(10**18*(min(ss)-total)))
for stem in ('COMMONPRIME','FARPARITY','CARDINALLIFT','TILTED'):
    subdoc=Path(stem+'.md').read_text()
    assert assumption in subdoc.splitlines() and subdoc.count("$$")%2==0
assert r'\tag{4400}' in current and r'\tag{4405}' in Path('BRIDGEGRAM.md').read_text()
card=current.split('=== RESULT CARD ===')[-1]
assert r'\max_{c\in\{00,01,10,11\}}\frac{\mathbf B_c+\mathcal R_c}{a_c}\le1' in current
v=fields('code/receipts/farparity.txt')
assert v[2]==['initial','x1e12','369632127','additional','175','free','698'] and v[-1]==['PASS']
assert 369633000-int(v[2][2])-int(v[2][4])==int(v[2][6])
assert sum(map(int,v[1][-2:]))<175*10**6
assert F(2,2**64)+sum(F(1,2**i) for i in (75,63,70,100,70,100))<F(1,2**60)
vals=[]
sl=[]
for c,cash,norm,limit,margin in full[-6:-2]:
    a,=read_row(current,c+' final')
    a=F(a)
    assert 10**12*a==int(limit)+697
    vals.append(str(int(a*10**12)))
    sl.append(F(1,5)-a-F(int(cash)+int(norm),10**18)+F(698,10**12)-total)
    assert sl[-1]>F(841570,10**18)
assert min(map(int,vals))>new*10**12
print('parities x1e12',*vals,'rounded slack floor x1e18',*(int(s*10**18) for s in sl))
for name in ('SHAREDCUT','SHAREDNORM','COMMONLINE','COMMONFIX','COMMONRECT','COMMONGRID'):
    txt=Path(name+'.md').read_text()
    assert assumption in txt.splitlines() and txt.count("$$")%2==0
assert r'\tag{5600}' in current and r'\tag{5657}' in Path('SHAREDCUT.md').read_text()
assert r'\max_{c\in\{00,01,10,11\}}\sup_{J\ge257}\min_{\mathcal D\in\mathscr D_{c,J}}\mathbf K_{c,J}(\mathcal D)/d_c\le1' in card
norms=fields('code/receipts/sharednorm.txt')
dc=[]
for c,cash,norm,limit,margin in full[-6:-2]:
    d,alone,paired=read_row(current,c+' joint')
    assert int(d)==2*10**17-int(cash)+697*10**6
    check,=[r for r in norms if r[:2]==['test',c]]
    assert check[2:4]==[d,alone] and check[-1]=='535' and int(alone)>int(limit)+697
    jr,=[r for r in norms if r[:3]==['joint',c,'nonzero']]
    assert jr[-4:-2]==['room',paired]
    dc.append(d)
assert '、'.join(dc) in card
supp=fields('code/receipts/sharedcut.txt')
assert supp[-1]==['PASS'] and supp[0][-1]=='758414'
allow=F(1,10**12)-total
assert int(10**18*allow)==758414 and allow>F(758414,10**18)
print('joint x1e18',*dc,'strict slack floor x1e18',int(10**18*allow))
print('PASS')
