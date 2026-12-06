U=Polrev([501228532251972,7584175557,22030,73357241204652567645542560]);
V=Polrev([1005558538971546,1956284379,2214,-258332181548692548]);
W=Polrev([6212112102,316809549,79153767]);
Z=Polrev([6849037377,354927825,161030268]);
t=5^10; g=(x+t)^27-(x+t)^20+3^540-3^113+7986363;
J=U^2+V^2+x*(W^2+Z^2); h=-x*g*J;
ck(b)=if(!b,error("check failed"));

ii=Mod(y,y^2+1);
R=polresultant(U+ii*V,W+ii*Z);
RN=polcoef(lift(R*subst(lift(R),y,-ii)),0);
ck(valuation(RN,53)==1 && valuation(RN,173)==1 && valuation(polcoef(J,0),39929)==1);
L(F,r,p)=(r-p*lift(Mod(subst(F,x,r)/p,p)/Mod(subst(F',x,r),p)))%p^2;
data(p,i,r,a)={my(k=L(x^2+1,i%p,p),u=L(J,r,p),A=U+k*V,Ab=U-k*V,B=W+k*Z,Bb=W-k*Z,F=A+a*B,E=x*Bb-a*Ab);ck(subst(F,x,r)%p==0 && subst(E,x,r)%p==0);[u,subst(Ab,x,u)%p^2,subst(B,x,u)%p^2,subst(F',x,r)%p,subst(E',x,r)%p,subst(J',x,r)%p,subst(g,x,u)%p^2]};
table(p,i,r,a)={my(v=data(p,i,r,a),q,s);if(v[2]%p==0,ck(v[2]!=0 && v[3]%p!=0 && v[5]!=0);q=lift(-Mod(v[4],p)/Mod(v[3],p));s=1,ck(v[3]!=0 && v[3]%p==0 && v[4]!=0);q=lift(Mod(v[5],p)/Mod(v[2],p));s=-1);ck(r!=0 && v[6] && v[7]%p);[q,s]};
ck(table(53,23,16,30)==[43,-1] && table(53,-23,16,3)==[31,1]);
ck(table(173,80,126,145)==[107,1] && table(173,-80,126,91)==[113,-1]);

veto(F,p)={F*=Mod(1,p);if(!F,return(0));my(M=factor(F));for(j=1,matsize(M)[1],my(f=M[j,1]);if(M[j,2]%2 && Mod(h*Mod(1,p),f)^((p^poldegree(f)-1)/2)==-1,return(1)));0};
count(p,i,r,a,b0)={my(n=0);for(b=0,p-1,if(b==b0,next);my(s=a+b*(x-r));if(!veto(U+i*V+s*(W+i*Z),p)&&!veto(x*(W-i*Z)-s*(U-i*V),p),n++));n};
ck([count(53,23,16,30,43),count(53,-23,16,3,31),count(173,80,126,145,107),count(173,-80,126,91,113)]==[8,8,22,15]);

p=39929; i=-14772; v=data(p,i,0,29144);
ck(v[2]%p==0 && v[2]!=0 && v[3]%p!=0 && v[5]!=0 && v[6]!=0 && v[7]%p==0 && v[7]!=0);
r=v[1]; rho=r/p;
sig0=lift(-Mod(polcoef(g,0)/p,p)/Mod(polcoef(g,1),p));
K=Mod(rho*(v[7]/p)*v[6],p)*Mod(v[2]/p,p)/Mod(v[3]*v[5],p);
T0=K*(-rho); T1=K*(sig0-rho);
ck([rho,sig0,v[4],v[3]%p,lift(T0),lift(T1)]==[4386,889,37858,2345,8267,19109]);
ck(kronecker(lift(T1/T0),p)==1);
ck(lift(-Mod(v[4],p)/Mod(v[3],p))==38755);
ch(b)=kronecker(lift(T0*Mod(v[4]+v[3]*b,p)),p);
ck([ch(0),ch(3)]==[-1,1]);
ck(kronecker(lift(Mod(-(polcoef(J,0)/p)*(polcoef(g,0)/p),p)),p)==1);
print("PASS affine paired branches");
