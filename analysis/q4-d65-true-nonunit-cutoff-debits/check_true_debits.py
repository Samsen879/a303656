from pathlib import Path
p=Path(__file__).with_name("q-reciprocity-prefix.py").resolve()
s=p.read_text()
token="    print(phase,'nonzero mod-77"
assert s.count(token)==1
s=s.replace(token,"    m = mm[0]\n    V = [b-a for a,b in zip(m,mm[1])]\n\n    def nu(l,i):\n        a,b = (pow(M//l**2*row[i],-1,l*l) for row in (mm[1],m))\n        assert (a-b)%l == 0\n        return ((a-b)%l**2)//l\n\n    tau = sum(F(2*(nu(l,0)-nu(l,1)),l) for l in (7,11))%1\n    assert tau == F(53,77)\n    cases = {73: ((4261,1088),(73,57)), 181: ((4261,869),(8317,2676))}\n    for i,(p,k) in enumerate(cases[phase]):\n        x = p*p\n        assert x < m[i] and gcd(x,M*m[i]) == 1\n        assert x//gcd(x,V[i]) == p\n        beta = 4*h*pow(M,-1,x)\n        for r in (0,1,2,p-1,p):\n            phase_diff = beta*(pow(m[i]+V[i]*r,-1,x)-pow(m[i],-1,x))\n            assert (F(phase_diff,x)-F(k*r,p)).denominator == 1\n        y = m[1-i]//3\n        while gcd(y,M*V[1-i]*m[1-i]) > 1:\n            y += 1\n        edge = F(1,root(X,40))\n        n = (y*(F(k,p)+tau-edge))//1\n        assert F(k,p)-F(n+1,y)+tau < edge <= F(k,p)-F(n,y)+tau\n\n    print(phase, \"nonunit periods and true frequency edge passed\")\n"+token)
exec(compile(s,str(p),"exec"),{"__name__":"__main__","__file__":str(p)})
