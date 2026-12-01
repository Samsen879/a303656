ck(b)=if(!b,error("assertion failed"));
t=5^10;
G=x^27-x^20+3^540-3^113+7986363;
J=Polrev([1262378016842056331057095518900,
  11537212789122740103355209,96681450538372321944,
  73537484158587515568781932781316410294422,
  1112708390335816053880288912559075518,
  3232120046333129426631037033169,
  5381284837157576560703925766973939987866125002085904]);

U=Polrev([501228532251972,7584175557,22030,73357241204652567645542560]);
V=Polrev([1005558538971546,1956284379,2214,-258332181548692548]);
W=Polrev([6212112102,316809549,79153767]);
Z=Polrev([6849037377,354927825,161030268]);
ap=U+I*V; bp=W+I*Z;
ck(J==ap*conj(ap)+x*bp*conj(bp));

j=J/pollead(J);
NF(f)={my(v=vector(6,k,(f*x^(k-1))%j));matdet(matrix(6,6,i,k,polcoef(v[k],i-1)))};
na=NF(ap); nb=NF(bp);
ck(na!=0 && nb!=0);
ck(norm(na/nb)==polcoef(J,0)/pollead(J));
c0=21*(100+173*I)*(polcoef(U,0)+I*polcoef(V,0));
ck(norm(c0)==441*39929*polcoef(J,0));

g=subst(G,x,x+t);
C=polcoef(g,0)/(441*39929);
ck(denominator(C)==1 && logint(C,2)+1==832 && C%8==1);
ck(polisirreducible(J*Mod(1,73)) && (27^2+1)%73==0);
ck(polsturm(J)==0);
ck(polcoef(J,0)%2==0 && polcoef(J,1)%2==1);
ck(gcd(C,poldisc(J)*pollead(J))==1);
for(i=1,3,my(p=[11,19,43][i],f=J*Mod(1,p),m=factor(f));ck(poldegree(f)==6 && poldegree(gcd(f,f'))==0);ck(vecsort(apply(poldegree,Vec(m[,1])))==if(i<3,[2,4],[1,2,3])));
ck(209%8==1 && 473%8==1);

p=37; ii=6;
ck((ii^2+1)%p==0);
a37=(U+ii*V)*Mod(1,p); b37=(W+ii*Z)*Mod(1,p);
ac=(U-ii*V)*Mod(1,p); bc=(W-ii*Z)*Mod(1,p);
g37=g*Mod(1,p);
ck(poldegree(a37)==3 && poldegree(b37)==2);
ck(polisirreducible(a37) && polisirreducible(b37));
ck(Mod(-g37*b37*bc,a37)^((p^3-1)/2)==-1);
ck(Mod(-x*g37*a37*ac,b37)^((p^2-1)/2)==-1);
print("Sextic norm lift, strict norm controls, and ordinate vetoes verified.");
