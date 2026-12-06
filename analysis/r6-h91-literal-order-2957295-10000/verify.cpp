#include <algorithm>
#include <iostream>
#include <array>
#include <cassert>
#include <gmpxx.h>
#include <utility>

using Z = mpz_class;
using R = std::array<Z,2>;
#include "frozen.inc"

R sub(const R& a,const R& b) { return {a[0]-b[0],a[1]-b[1]}; }
R mul(const R& a,const R& b,const Z& M=0) {
    Z p=a[0]*b[0], q=a[1]*b[1];
    R r={p-49284*q,(a[0]+a[1])*(b[0]+b[1])-p-357*q};
    if (M!=0)
        for (Z& x:r) mpz_mod(x.get_mpz_t(),x.get_mpz_t(),M.get_mpz_t());
    return r;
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
    Z d; mpz_gcd(d.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t()); return d;
}
R divide(const R& a,const R& b) {
    Z N=norm(b); assert(N>0);
    R z=mul(a,{b[0]-356*b[1],-b[1]});
    for (Z& x:z) { assert(x%N==0); x/=N; }
    return z;
}
R half(unsigned long m,const R& t) {
    auto [a,b]=D((m-1)/2,t);
    return divide(sub(b,a),sub(t,{2,0}));
}

#include <map>
#include <vector>
std::vector<unsigned long> divisors(unsigned long d) {
 std::vector<unsigned long> ds;
 for(unsigned long a=2; a*a<=d; ++a) if(d%a==0) {ds.push_back(a); if(a!=d/a) ds.push_back(d/a);}
 ds.push_back(d);
 std::sort(ds.begin(),ds.end());return ds;
}
std::map<unsigned long,R> small_factors(const R &t) {
 std::map<unsigned long,R> out;
 for(auto d:divisors(165)) {
   if(d==1) continue;
   auto v=half(d,t);
   for(auto &[k,a]:out) if(d%k==0) v=divide(v,a);
   out.emplace(d,std::move(v));
 }
 return out;
}
int main() {
 const unsigned long m=2957295,c=800287,g=600836544,p=17923;
 const Z G=gcd(E,S),B=S/G,k=E/G;
 assert(G==g && B%m==0 && k*c%m==1 && m==165*p);
 const Z X=39480499;
 R t={0,1},t1={4*X*X-2,0},tp=D(p,t).first;
 auto F=[&](unsigned long r,const Z &N) {return sub(D(r,t,N).first,D(g,t1,N).first);};
 auto base=small_factors(t), lift=small_factors(tp);
 size_t peak=0; Z prod=1;
 for(auto d:divisors(m)) {
   R a=d==p?half(p,t):d%p?base.at(d):divide(lift.at(d/p),base.at(d/p));
   Z N=norm(a);peak=std::max(peak,mpz_sizeinbase(N.get_mpz_t(),2));
   unsigned long w=c%d; w=std::min(w,d-w);
   R f=F(w,N);
   Z g1=gcd(N,norm(f)), y=a[1]*f[0]-a[0]*f[1];
   Z h=gcd(g1,y);assert(h==(d==5?5:1));
   if(d==11)assert(g1==23);
   if(d==m)assert(g1==1);
   prod*=h;
 }
 assert(peak==11175310 && prod==5);
 const Z M=1250000; Z n=norm(F(c,M)),v;
 mpz_mod(v.get_mpz_t(),n.get_mpz_t(),M.get_mpz_t());
 assert(v==390000 && 5*M-16*v==10000);
 std::cout<<"PASS exact native 10000 membership at m=2957295; largest primitive norm bits "<<peak<<std::endl;
}
