#include <array>
#include <cassert>
#include <iostream>
#include <gmpxx.h>
using Z=mpz_class;
struct R {Z a,b;};
R add(const R& x,const R& y){return {x.a+y.a,x.b+y.b};}
R sub(const R& x,const R& y){return {x.a-y.a,x.b-y.b};}
R mul(const R& x,const R& y){
 Z bb=x.b*y.b;
 return {x.a*y.a-28164*bb,x.a*y.b+x.b*y.a+49284*bb};
}
R divexact(const R& a,const R& w){
 R xw=mul({0,1},w);
 Z D=w.a*xw.b-w.b*xw.a;
 Z n0=a.a*xw.b-a.b*xw.a,n1=w.a*a.b-w.b*a.a;
 assert(D!=0 && n0%D==0 && n1%D==0);
 R r={n0/D,n1/D}, chk=mul(r,w);
 assert(chk.a==a.a && chk.b==a.b);return r;
}
R dickson(unsigned long n,const R& x){
 R a={2,0},b=x;
 if(!n)return a;
 unsigned long m=1;while(m<=n/2)m<<=1;
 for(;m;m>>=1){
  R aa=sub(mul(a,a),{2,0}),ab=sub(mul(a,b),x),bb=sub(mul(b,b),{2,0});
  if(n&m){a=ab;b=bb;}else{a=aa;b=ab;}
 }
 return a;
}
R L(unsigned long n,const R& x){
 assert(n%2);
 return divexact(sub(dickson((n+1)/2,x),dickson((n-1)/2,x)),sub(x,{2,0}));
}
Z gcd(const Z&a,const Z&b){Z g;mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return g;}
Z cg(const R&x){return gcd(x.a,x.b);}
Z ig(const R&a,const R&b){
 const R x={0,1};
 std::array<R,4> cs={a,mul(x,a),b,mul(x,b)};
 Z g1=0,g2=0;
 for(unsigned i=0;i<4;i++){
  g1=gcd(g1,cg(cs[i]));
  for(unsigned j=i+1;j<4;j++)g2=gcd(g2,Z(cs[i].a*cs[j].b-cs[i].b*cs[j].a));
 }
 assert(g1>0 && g2%g1==0);
 return g2/g1;
}
int main(){
 constexpr auto a=457UL,b=2017UL,d=a*b;
 assert(d==921769);
 R x={0,1},y={49284,-1},x3=dickson(3,x);
 for(auto [k,T]: {std::pair{1,x},std::pair{3,x3}}){
  R ld=L(d,T), prim=divexact(ld,mul(L(a,T),L(b,T)));
  assert(cg(ld)==(k==1 ? Z(20278919) : Z(20278919)*60509));
  assert(cg(prim)==20278919);
  std::cout<<"fold "<<k<<" broad "<<cg(ld)<<" primitive "<<cg(prim)<<'\n';
 }
 Z mixed=ig(L(a,dickson(15,x)),L(b,dickson(15,y)));
 assert(mixed==1);
 std::cout<<"asymmetric 15-fold ideal scalar: "<<mixed<<'\n';
}
