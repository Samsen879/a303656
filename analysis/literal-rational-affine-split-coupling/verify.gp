U=Polrev([501228532251972,7584175557,22030,73357241204652567645542560]);
V=Polrev([1005558538971546,1956284379,2214,-258332181548692548]);
W=Polrev([6212112102,316809549,79153767]);
Z=Polrev([6849037377,354927825,161030268]);
t=5^10; g=(x+t)^27-(x+t)^20+3^540-3^113+7986363;
J=U^2+V^2+x*(W^2+Z^2); h=-x*g*J;
ck(b)=if(!b,error("check failed"));

bad(F,p)={F*=Mod(1,p);if(!F,return(0));my(M=factor(F));for(j=1,matsize(M)[1],my(f=M[j,1]);if(M[j,2]%2&&Mod(h*Mod(1,p),f)^((p^poldegree(f)-1)/2)==-1,return(1)));0};
gate(p,i,l,a,b)={my(k=a+b*x);!bad(l*(U+i*V)+k*(W+i*Z),p)&&!bad(l*x*(W-i*Z)-k*(U-i*V),p)};
joint(p,i)={my(L=List());for(l=0,1,for(a=0,p-1,for(b=0,p-1,if(!l&&!(a==1||(a==0&&b==1)),next);if(gate(p,i,l,a,b)&&gate(p,-i,l,a,b),listput(L,[l,a,b])))));Vec(L)};
ratios(S,p)={ck(sum(j=1,#S,S[j][1]!=1||S[j][2]==0||S[j][3]==0)==0);Set(apply(v->lift(Mod(v[3],p)/Mod(v[2]^2,p)),S))};

S=joint(5,2); T=joint(17,4);
ck(S==[[1,1,1],[1,2,2]] && #T==10);
ck(ratios(S,5)==[1,3]);
ck(ratios(T,17)==[3,6,8,9,10,12,13,15]);

B=W-2*Z; Ab=U+2*V; f=x+3;
ck(subst(B,x,-3)%5==0 && subst(B',x,-3)%5!=0);
ck(subst(Ab,x,-3)%5!=0 && kronecker(subst(h,x,-3)%5,5)==-1);
ck(bad(f*Ab,5));
print("PASS coupled global class and denominator gates");
