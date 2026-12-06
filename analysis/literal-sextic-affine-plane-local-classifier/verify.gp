t=5^10; g=(x+t)^27-(x+t)^20+3^540-3^113+7986363;
U=Polrev([501228532251972,7584175557,22030,73357241204652567645542560]);
V=Polrev([1005558538971546,1956284379,2214,-258332181548692548]);
W=Polrev([6212112102,316809549,79153767]);
Z=Polrev([6849037377,354927825,161030268]);
J=U^2+V^2+x*(W^2+Z^2); h=-x*g*J;
ck(b)=if(!b,error("check failed"));
ck(polcoef(J,0)==1262378016842056331057095518900);
ck(polcoef(g,0)%(441*39929)==0);
C=polcoef(g,0)/(441*39929); ck(2^831<=C && C<2^832);

red(F,p)=F*Mod(1,p);
pair(i,v)={my(l=v[1],k=v[2]+v[3]*x);
  [l*(U+i*V)+k*(W+i*Z),l*x*(W-i*Z)-k*(U-i*V)]};
word(f,p)={f=red(f,p);if(!f,return([[0,0,-2]]));my(Q=factor(f));
  vector(matsize(Q)[1],j,[liftall(Q[j,1]),Q[j,2],
    lift(polcoef(lift(Mod(red(h,p),Q[j,1])^((p^poldegree(Q[j,1])-1)/2)),0))%p])};
bad(w,p)=sum(j=1,#w,w[j][2]%2 && w[j][3]==p-1);
screen(p,i)={my(L=List());
  for(l=0,1,for(a=0,p-1,for(b=0,p-1,
    if(!l && !(a==1 || (a==0 && b==1)),next);
    my(v=[l,a,b],f=pair(i,v),u=word(f[1],p),w=word(f[2],p));
    if(!bad(u,p)&&!bad(w,p),listput(L,[v,u,w])))));
  Vec(L)};
roots(F,p,n,r)={for(j=1,n-1,
  r-=p^j*lift(Mod(subst(F,x,r)/p^j,p)/Mod(subst(F',x,r),p)));
  r%p^n};
out(p,i,v,j)={my(w=word(pair(i,v)[j],p));
  ck(sum(k=1,#w,w[k][3]!=1&&w[k][1]!=x)==0)};

ck(apply(q->q[1],screen(5,2))==[[1,1,1],[1,2,2],[1,3,3]]);
M=screen(5,-2);
ck(apply(q->q[1],M)==[[1,1,1],[1,2,2],[1,2,4],[1,4,4]]);
for(j=1,3,out(5,2,[1,j,j],1);out(5,2,[1,j,j],2));
for(j=1,#M,ck(sum(k=2,3,sum(l=1,#M[j][k],M[j][k][l][3]!=1))==0));
i5=roots(x^2+1,5,8,2);
ck([polcoef(g,0)%5,polcoef(J,0)/25%5,polcoef(J,1)%5,pollead(h)%5]==[1,1,4,1]);
ck((polcoef(U-i5*V,0)/25)%5==4);
f=pair(i5,[1,16,1]); r=roots(f[2],5,8,0);
ck(valuation(polcoef(f[1],0),5)==2 && red(f[1],5)==red(2*x^3,5));
ck([r,subst(h,x,r)%5^8]==[276650,218750]);
f=pair(i5,[1,2,2]);
ck(lift(red(subst(f[2],x,5*x)/25,5))==2*x^2+x+2);
ck(poldegree(red(f[1],5))==2);
f=pair(i5,[1,3,3]); r=roots(f[2],5,3,0);
ck(r==50 && kronecker(subst(h,x,r)/5^4,5)==-1);

i17=roots(x^2+1,17,3,4);
ck([polcoef(J,0)/17%17,polcoef(J,1)%17,polcoef(g,0)%17,
    polcoef(U-i17*V,0)/17%17,polcoef(U-i17*V,1)%17,
    polcoef(W-i17*Z,0)%17,pollead(h)%17]==[2,1,1,2,2,10,9]);
veto17(s)={my(L=screen(17,s*4),R=0,K=List());
  for(j=1,#L,my(q=L[j],v=q[1],a=v[2]);ck(v[1]==1);
    if(s==1&&a&&a!=5,my(u=Mod(a,17)/Mod(5-a,17));
       if(kronecker(lift(-u*(2+u)),17)==-1,R++;next));
    my(E=List(),ok=0);
    for(k=2,3,for(w=1,#q[k],my(e=q[k][w]);
      if(poldegree(e[1])==1&&e[2]==1&&e[3]==0&&e[1]!=x,
         listput(E,[k-1,roots(h,17,2,(-polcoef(e[1],0))%17)]))));
    for(c=0,16,for(d=0,16,my(f=pair(s*i17,v+[0,17*c,17*d]));
      if(sum(k=1,#E,subst(f[E[k][1]],x,E[k][2])%289!=0)==0,
         ok=1;break(2))));
    if(!ok,listput(K,v)));
  [#L,R,Vec(K)]};
ck(veto17(1)==[54,29,[[1,5,10]]]);
ck(veto17(-1)==[52,0,[[1,15,12],[1,16,16]]]);
forced17()={my(R=List(),L=screen(17,4));
  for(j=1,#L,my(q=L[j],a=q[1][2]);if(a==0||a==10,next);
    if(sum(k=1,#q[2],q[2][k][3]!=1)||
       sum(k=1,#q[3],q[3][k][3]!=1&&q[3][k][1]!=x),next);
    if(a!=5,my(u=Mod(a,17)/Mod(5-a,17));
       if(kronecker(lift(-u*(2+u)),17)!=1,next));
    listput(R,q[1]));
  Vec(R)};
ck(forced17()==[[1,1,15],[1,2,1],[1,2,4],[1,3,5],[1,5,4],
                 [1,5,12],[1,5,16],[1,8,11],[1,9,3],[1,9,10]]);
M=screen(17,-4);
ck(sum(j=1,#M,sum(k=2,3,sum(l=1,#M[j][k],M[j][k][l][3]!=1))==0)==27);

full(p,i,v)={my(f=pair(i,v));
  for(j=1,2,my(w=word(f[j],p));
    ck(poldegree(red(f[j],p))==j+2 &&
       sum(k=1,#w,w[k][3]!=1 || w[k][2]!=1)==0))};
full(17,-4,[1,1,12]); full(37,6,[1,2,2]); full(37,-6,[1,1,4]);
at(c,d,p,i)=[1,(c[1]+i*c[2])%p,(d[1]+i*d[2])%p];
c=[68877,24750]; d=[75002,33750];
cc=[7252,69375]; dd=[30377,23125];
forstep(s=1,-1,-2,
  ck(at(c,d,125,s*i5)==[1,2,2]);
  ck(at(c,d,17,s*4)==if(s==1,[1,2,1],[1,1,12]));
  ck(at(c,d,37,s*6)==if(s==1,[1,2,2],[1,1,4]));
  ck(at(cc,dd,125,s*i5)==[1,2,2]);
  ck(at(cc,dd,17,s*4)==at(c,d,17,s*4)));
ck(at(cc,dd,37,6)==[1,0,0] && bad(word(U+6*V,37),37));
f=pair(5,at(c,d,13,5));
ck(setsearch(Set(word(f[1],13)),[x^2+2*x+6,1,12])>0);
ck(poldegree(gcd(red(pair(6,at(c,d,37,6))[1],37),
                  red(pair(-6,at(c,d,37,-6))[2],37)))==0);
print("PASS affine classifiers and CRT controls");
