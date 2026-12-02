U=Polrev([501228532251972,7584175557,22030,73357241204652567645542560]);
V=Polrev([1005558538971546,1956284379,2214,-258332181548692548]);
W=Polrev([6212112102,316809549,79153767]);
Z=Polrev([6849037377,354927825,161030268]);
t=5^10; g=(x+t)^27-(x+t)^20+3^540-3^113+7986363;
J=U^2+V^2+x*(W^2+Z^2); h=-x*g*J;
ck(b)=if(!b,error("check failed"));
P(i,c,d)=[U+i*V+(c+d*x)*(W+i*Z),x*(W-i*Z)-(c+d*x)*(U-i*V)];
info(F,p)={my(T=factor(F*Mod(1,p)));vector(matsize(T)[1],j,[liftall(T[j,1]),T[j,2],lift(polcoef(lift(Mod(h*Mod(1,p),T[j,1])^((p^poldegree(T[j,1])-1)/2)),0))])};

\\ Rows are [p, i, residual branch, s at branch, slope].
rows=[[53,-23,16,3,31],[173,80,126,145,107],[173,-80,126,91,113],[18541,-6526,10997,0,2146],[18541,-6526,10997,0,3738]];
for(j=1,#rows,my(v=rows[j],p=v[1],F=P(v[2],v[4]-v[5]*v[3],v[5]));ck(sum(k=1,2,my(M=info(F[k],p));sum(l=1,#M,M[l][2]==1&&M[l][3]==p-1))>0));

p=53; rr=16; ir=23;
rt(F,k,a)={for(j=1,k-1,a-=p^j*lift(Mod(subst(F,x,a)/p^j,p)/Mod(subst(F',x,a),p)));a%p^k};
i0=rt(x^2+1,9,ir); r=rt(J,9,rr);
ck([valuation(subst(U-i0*V,x,r),p),valuation(subst(W+i0*Z,x,r),p)]==[0,1]);
ck((r*subst(g,x,r)*subst(J',x,r))%p!=0);
F=P(ir,31,43);
ck(info(F[1],p)==[[x+37,1,0],[x^2+15*x+41,1,1]]);
ck(info(F[2],p)==[[x+37,2,0],[x^2+27*x+49,1,1]]);
hs(z,j)={my(v=subst(h,x,z));ck(valuation(v,p)==j);kronecker(lift(Mod(v/p^j,p)),p)};

ck(448883308913%p==31);
F=P(i0,448883308913,43);
z=rt(F[1],8,rr); ck(hs(z,2)==1);
ck([valuation(subst(F[2],x,r),p),valuation(subst(F[2]',x,r),p),valuation(subst(F[2]'',x,r)/2,p)]==[1,1,0]);

ck([168601969327%p,910537990919%p]==[31,43]);
F=P(i0,168601969327,910537990919);
z=rt(F[1],8,rr); ck(hs(z,5)==1);
z1=r+2*p^2; z2=r+8*p^2;
ck(valuation(z1-z2,p)==2);
ck(subst(F[2],x,z1)%p^6==0 && subst(F[2],x,z2)%p^6==0);
ck(valuation(subst(F[2]',x,z1),p)==2 && valuation(subst(F[2]',x,z2),p)==2);
ck(hs(z1,2)==1 && hs(z2,2)==1);
print("PASS six repeated derivative sectors and field counts");
