#include <algorithm>
#include <array>
#include <cassert>
#include <gmpxx.h>
#include <utility>

using Z=mpz_class;
using R=std::array<Z,2>;
#include "frozen.inc"
constexpr std::array<unsigned long,4> primes={17923,11,5,3};

R sub(const R& a,const R& b) { return {a[0]-b[0],a[1]-b[1]}; }
R mul(const R& a,const R& b,const Z& M=0) {
    Z p=a[0]*b[0], q=a[1]*b[1];
    R z={p-49284*q,(a[0]+a[1])*(b[0]+b[1])-p-357*q};
    if (M!=0)
        for (Z& v:z) mpz_mod(v.get_mpz_t(),v.get_mpz_t(),M.get_mpz_t());
    return z;
}
std::pair<R,R> D(unsigned long n,const R& t,const Z& M=0) {
    if (!n) return {{2,0},t};
    auto [a,b]=D(n/2,t,M);
    R y=sub(mul(a,b,M),t);
    if (n%2) return {y,sub(mul(b,b,M),{2,0})};
    return {sub(mul(a,a,M),{2,0}),y};
}
Z norm(const R& a) { return a[0]*a[0]-356*a[0]*a[1]+49284*a[1]*a[1]; }
Z gcd(const Z& a,const Z& b) {
    Z d,u,v;
    mpz_gcdext(d.get_mpz_t(),u.get_mpz_t(),v.get_mpz_t(),
               a.get_mpz_t(),b.get_mpz_t());
    assert(u*a+v*b==d);
    return d;
}
R divide(const R& a,const R& b) {
    Z N=norm(b); assert(N>0);
    R z=mul(a,{b[0]-356*b[1],-b[1]});
    for (Z& x:z) { assert(x%N==0); x/=N; }
    return z;
}
R psi(unsigned long d,const R& t) {
    for (unsigned long p:primes) if (d%p==0) {
        if (d==p) {
            auto [a,b]=D((p-1)/2,t);
            return divide(sub(b,a),sub(t,{2,0}));
        }
        return divide(psi(d/p,D(p,t).first),psi(d/p,t));
    }
    assert(false);
    return {0,0};
}

#include <iostream>
std::pair<Z,Z> dscalar(unsigned long n,const Z &T,const Z &M) {
    if(!n) return {2,T};
    auto [a,b]=dscalar(n/2,T,M);
    Z x=a*b-T,Y;
    mpz_mod(x.get_mpz_t(),x.get_mpz_t(),M.get_mpz_t());
    Y=n%2?b*b-2:a*a-2;
    mpz_mod(Y.get_mpz_t(),Y.get_mpz_t(),M.get_mpz_t());
    return n%2?std::pair<Z,Z>{x,Y}:std::pair<Z,Z>{Y,x};
}

int main(){
 const Z g=gcd(E,S),B=S/g,k=E/g;
 const unsigned long m=44359425,c=800287,m0=2957295;
 assert(g==600836544&&B%m==0&&m==15*m0&&k*c%m==1);
 assert(k*c%8871885==1&&k*c%14786475==1);
 const R t={0,1}, t15=D(15,t).first;
 const Z X=39480499,T1=4*X*X-2;
 auto f2=[&](unsigned long r,const Z &M){return sub(D(r,t,M).first,D(g.get_ui(),R{T1,0},M).first);};
 for(auto d: {225UL,2475UL,4032675UL,44359425UL}){
   R a=psi(d/15,t15);
   Z cc;mpz_gcd(cc.get_mpz_t(),a[0].get_mpz_t(),a[1].get_mpz_t());assert(cc>0);
   R u={a[0]/cc,a[1]/cc};
   if(cc!=1){
      Z val=norm(f2(c,cc)),nr;
      mpz_mod(nr.get_mpz_t(),val.get_mpz_t(),cc.get_mpz_t());
      assert(gcd(cc,nr)==1);
      if(d==m){
         assert(cc==266156551&&cc==6*m+1&&nr==122274037);
         assert(35041484*cc-76275559*nr==1);
      }
   }
   Z N=norm(u),binv;
   assert(mpz_invert(binv.get_mpz_t(),u[1].get_mpz_t(),N.get_mpz_t())==1);
   Z eval=-u[0]*binv;
   mpz_mod(eval.get_mpz_t(),eval.get_mpz_t(),N.get_mpz_t());
   assert((eval*eval+356*eval+49284)%N==0);
   unsigned long r=std::min(c%d,d-c%d);
   Z val=dscalar(r,eval,N).first-dscalar(g.get_ui(),T1,N).first,H;
   mpz_gcd(H.get_mpz_t(),val.get_mpz_t(),N.get_mpz_t());
   assert(H==1);
   if(d==m)assert(mpz_sizeinbase(N.get_mpz_t(),2)==167629590);
   std::cout<<"sector "<<d<<" content "<<cc<<" primitive norm bits "<<mpz_sizeinbase(N.get_mpz_t(),2)<<" gcd "<<H<<std::endl;
 }
 Z M=31250000,nr,r=norm(f2(c,M));
 mpz_mod(nr.get_mpz_t(),r.get_mpz_t(),M.get_mpz_t());
 assert(nr==19140000&&-373*M+609*nr==10000);
 std::cout<<"PASS four new sector identities and native final 10000"<<std::endl;
}
