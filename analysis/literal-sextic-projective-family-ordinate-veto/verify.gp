ck(b)=if(!b,error("assertion failed"));
t=5^10;
G=x^27-x^20+3^540-3^113+7986363;
U=Polrev([501228532251972,7584175557,22030,73357241204652567645542560]);
V=Polrev([1005558538971546,1956284379,2214,-258332181548692548]);
W=Polrev([6212112102,316809549,79153767]);
Z=Polrev([6849037377,354927825,161030268]);
J=U^2+V^2+x*(W^2+Z^2);
g=subst(G,x,x+t);
h=-x*g*J;
ck(polsturm(J)==0);
ck(polisirreducible(J*Mod(1,73)) && (27^2+1)%73==0);
ck(poldegree((U+6*V)*Mod(1,37))==3 && polisirreducible((U+6*V)*Mod(1,37)));
ck(poldegree((W+6*Z)*Mod(1,37))==2 && polisirreducible((W+6*Z)*Mod(1,37)));

veto(f,H,p)={
  if(!f,return(0));
  my(F=factor(f));
  for(i=1,matsize(F)[1],
    if(F[i,2]==1 && Mod(H,F[i,1])^((p^poldegree(F[i,1])-1)/2)==-1,
       return(1)));
  0
};
good(f,H,p)={
  my(F=factor(f));
  for(i=1,matsize(F)[1],
    if(F[i,2]!=1 || Mod(H,F[i,1])^((p^poldegree(F[i,1])-1)/2)!=1,
       return(0)));
  1
};
test(p,ii,l,k)={
  my(ap=(U+ii*V)*Mod(1,p),am=(U-ii*V)*Mod(1,p),
     bp=(W+ii*Z)*Mod(1,p),bm=(W-ii*Z)*Mod(1,p),H=h*Mod(1,p));
  veto(l*ap+k*bp,H,p)||veto(l*x*bm-k*am,H,p)
};
for(s=0,5,ck(test(5,2,s!=5,if(s==5,1,s))));
for(s=0,17,ck(test(17,4,s!=17,if(s==17,1,s)*(1+x))));

aff(ii)={
  my(v=List());
  for(l=0,1,for(a=0,4,for(b=0,4,
    if(l || a==1 || (a==0 && b==1),
       if(!test(5,ii,l,a+b*x),listput(v,[l,a,b]))))));
  Vec(v)
};
ck(aff(2)==[[1,1,1],[1,2,2],[1,3,3]]);
ck(aff(-2)==[[1,1,1],[1,2,2],[1,2,4],[1,4,4]]);

\\ Actual local control, retaining enough digits of i for the near cluster.
s=2*(1+x); ii=57;
ck((ii^2+1)%125==0 && ii%5==2);
N1=U+ii*V+s*(W+ii*Z); D2=x*(W-ii*Z)-s*(U-ii*V);
N2=U-ii*V+s*(W-ii*Z); D1=x*(W+ii*Z)-s*(U+ii*V);
H5=h*Mod(1,5);
ck(valuation(polcoef(N1,3),5)==1 && polcoef(N1,2)%5==2);
ck(good(N1*Mod(1,5),H5,5));
ck(lift((subst(D2,x,5*x)/25)*Mod(1,5))==2*x^2+x+2);
ck(good((D2*Mod(1,5))/x^2,H5,5));
ck(poldegree(N2*Mod(1,5))==3 && good(N2*Mod(1,5),H5,5));
ck(poldegree(D1*Mod(1,5))==4 && good(D1*Mod(1,5),H5,5));
ck([valuation(polcoef(g,0),5),valuation(polcoef(J,0),5),valuation(polcoef(J,1),5)]==[0,2,0]);
ck((-polcoef(g,0)*polcoef(J,1))%5==1 && pollead(h)%5==1);

N17=(U+4*V+s*(W+4*Z))*Mod(1,17);
D17=(x*(W-4*Z)-s*(U-4*V))*Mod(1,17);
ck(poldegree(gcd(N17,N17'))==0 && poldegree(gcd(D17,D17'))==0);
ck(subst(N17,x,-1)==0 && subst(h,x,-1)%17==7);
ck(kronecker(7,17)==-1);
print("Both global family vetoes and the actual split-5 control verified.");
