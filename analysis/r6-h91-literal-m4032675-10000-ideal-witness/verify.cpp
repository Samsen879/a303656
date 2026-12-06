#include <gmpxx.h>
#include <cassert>
#include <iostream>
#include <utility>
using Z=mpz_class;
using R=std::pair<Z,Z>;
#include "frozen.inc"
Z gcd(const Z &a,const Z &b) { Z g; mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t()); return g; }
Z rem(const Z &a,const Z &m) { Z r; mpz_mod(r.get_mpz_t(),a.get_mpz_t(),m.get_mpz_t()); return r; }
R subtract(const R &a,const R &b) { return {a.first-b.first,a.second-b.second}; }
R red(R a,const Z &m) { return m==0 ? a : R{rem(a.first,m),rem(a.second,m)}; }
R mul(const R &x,const R &y) {
 Z bd=x.second*y.second;
 return {x.first*y.first-49284*bd,x.first*y.second+x.second*y.first-356*bd};
}
Z norm(const R &x) { return x.first*x.first-356*x.first*x.second+49284*x.second*x.second; }
std::pair<R,R> dickson(unsigned long n,const R &t,const Z &m) {
 R a{2,0},b=red(t,m),two{2,0};
 if(!n) return {a,b};
 for(unsigned long mask=1UL<<(8*sizeof(n)-1-__builtin_clzl(n)); mask;mask>>=1) {
   R mid=red(subtract(mul(a,b),t),m);
   if(n&mask) { a=std::move(mid); b=red(subtract(mul(b,b),two),m); }
   else { b=std::move(mid); a=red(subtract(mul(a,a),two),m); }
 }
 return {a,b};
}
int main() {
 const Z g=gcd(E,S), B=S/g, k=E/g;
 const unsigned long m=4032675, c=800287, j=(m-1)/2;
 assert(g==600836544 && B%m==0 && rem(k*c,m)==1);
 assert(m==9UL*25*17923);
 for(const unsigned long p:{3,5,17923}) {
   unsigned long t=m,d=1;
   while(t%p==0) {t/=p; d*=p;}
   assert(B%d==0&& (B/d)%p!=0);
 }
 const R T{0,1};
 auto [dj,dj1]=dickson(j,T,0);
 R L=mul(subtract(dj1,dj),R{-358,-1});
 assert(L.first%50000==0&&L.second%50000==0);
 L.first/=50000;L.second/=50000;
 const Z NL=norm(L);
 assert(NL>0&&mpz_sizeinbase(NL.get_mpz_t(),2)==31432305);
 std::cout<<"m divides B; Norm L bits = "<<mpz_sizeinbase(NL.get_mpz_t(),2)<<std::endl;
 const Z x=39480499,z=2496966;
 const R T1{2*(x*x+250*z*z),0};
 auto f2 = [&](const Z &mod) {return red(subtract(dickson(c,T,mod).first,dickson(g.get_ui(),T1,mod).first),mod);};
 const R f=f2(NL);
 const Z NX=norm(f),det=L.second*f.first-f.second*L.first;
 const Z G=gcd(NL,NX);
 assert(G==625 && gcd(G,det)==25);
 std::cout<<"norm-gcd "<<G<<", scalar gcd "<<gcd(G,det)<<std::endl;
 const Z K=31250000, r=rem(norm(f2(K)),K);
 assert(r==19140000 && -373*K+609*r==10000);
 std::cout<<"PASS exact 10000 ideal membership at original m = "<<m<<"; full B is not asserted\n";
}
