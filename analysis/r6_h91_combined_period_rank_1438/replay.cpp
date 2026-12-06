#include <algorithm>
#include <array>
#include <cassert>
#include <gmpxx.h>
#include <utility>

using Z=mpz_class;
using R=std::array<Z,2>;
#include "frozen.inc"
constexpr std::array<unsigned long,5> primes={17923,13,11,5,3};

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
        if ((d/p)%p==0) return psi(d/p,D(p,t).first);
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

#include <set>
#include <map>
#include <vector>
Z reduce(Z v,const Z &m) { Z w; mpz_mod(w.get_mpz_t(),v.get_mpz_t(),m.get_mpz_t()); return w; }
Z F(const Z&t){ return t*t+356*t+49284; }
Z bigD(const Z& e,const Z& t,const Z& n){
    Z v=0, u=2, z=reduce(t,n);
    for(size_t j=mpz_sizeinbase(e.get_mpz_t(),2);j-->0;) {
        v=reduce(u*z-t,n);
        if(mpz_tstbit(e.get_mpz_t(),j)){u=v;z=reduce(z*z-2,n);}
        else {u=reduce(u*u-2,n); z=v;}
    }
    return u;
}
Z sat(Z a,Z h){Z out=1;while(h>1){assert(a%h==0);a/=h;out*=h;h=gcd(a,h);}return out;}
R Dm(unsigned long n,const R&T,const Z&M){return D(n,T,M).first;}
Z rankSupport(const Z&A,const std::vector<R>&v,unsigned dim){
 Z x=A;
 for (unsigned i=0;i<v.size();++i) {
   if(dim==0) x=gcd(x,gcd(v[i][0],v[i][1]));
   else for(unsigned j=0;j<i;++j)x=gcd(x,v[i][0]*v[j][1]-v[i][1]*v[j][0]);
 }
 return sat(A,x);
}
int main(int argc,char**argv){
 assert(argc==2);unsigned which=std::stoi(argv[1]);
 const unsigned long m=which==1?15862275:16269825,g=600836544;
 const std::array<unsigned long,6> qs=which==1?std::array<unsigned long,6>{3,5,11,13,17,29}:std::array<unsigned long,6>{3,5,11,13,37,41};
 const Z b=S/g,t1=4*Z(39480499)*39480499-2;
 assert(gcd(E,S)==g && S%g==0&&b%m==0&&gcd(E/g,b)==1);
 const R T{0,1};
 auto [x,y]=D((m-1)/2,T);
 Z N=norm(sub(y,x));while(N%2==0)N/=2;while(N%5==0)N/=5;
 const Z A=gcd(N,bigD(Z(m)*g,t1,N)-2);
 assert(gcd(A,F(bigD(E,t1,A)))==1);
 assert(mpz_sizeinbase(N.get_mpz_t(),2)==(which==1?123637019UL:126813629UL));
 assert(mpz_sizeinbase(A.get_mpz_t(),2)==(which==1?704UL:484UL));
 std::cout<<"norm, period and original E "<<m<<" PASS"<<std::endl;
 std::map<unsigned long,Z> buckets{{1,A}};
 for(auto q:qs){
   unsigned long k=1; while(m%(k*q)==0)k*=q;
   Z prev=1;
   std::map<unsigned long,Z> next;
   for(unsigned long j=1;;j*=q){
    Z lo=sat(A,gcd(A,bigD(Z(m/(k/j))*g,t1,A)-2));
    assert(lo%prev==0 && gcd(lo/prev,prev)==1);
    for(const auto&[d,w]:buckets){Z z=gcd(w,lo/prev); if(z>1)next[d*j]=z;}
    prev=lo;if(j==k)break;
   }
   assert(prev==A);buckets=std::move(next);
 }
 unsigned num=0;Z check=1;std::map<unsigned long,Z> survivors;
 for(auto& [d,a]:buckets){
  assert(m%d==0 && sat(a,gcd(a,bigD(Z(d)*g,t1,a)-2))==a);
  check*=a;
  R C=sub(Dm(d,T,a),{2,0}),G{1,0};
  for(auto q:qs)if(d%q==0){
    assert(gcd(a,bigD(Z(d/q)*g,t1,a)-2)==1);
    G=mul(G,sub(Dm(d/q,T,a),{2,0}),a);
  }
  std::vector<R> u={C,mul(T,C,a)},v=u;v.push_back(G);v.push_back(mul(T,G,a));
  Z u0=rankSupport(a,u,0),u1=rankSupport(a,u,1),v0=rankSupport(a,v,0),v1=rankSupport(a,v,1);
  assert(u0%v0==0&&u1%u0==0);
  Z q= (u0/v0)*(u1/u0)/gcd(u1/u0,v1);
  if(q>1)survivors[d]=q;
  std::cout<<d<<" "<<a<<" -> "<<q<<std::endl;
 }
 assert(check==A && buckets.size()==(which==1?20:15));
 if(which==1){
   assert((survivors==std::map<unsigned long,Z>{{13,Z(181)},{5423,Z(37581391)}}));
   assert(buckets.at(96135)==17304299);
 }else assert((survivors==std::map<unsigned long,Z>{{13,Z(181)},{533,Z(44773)},{216931,Z(4772483)}}));
 auto c=[&](unsigned long d,unsigned long w,const Z&p,unsigned long v){
  Z ee=E+w*(S/d), pp=p*p; assert(gcd(ee,S)==g);
  assert(reduce(F(bigD(E,t1,p)),p)!=0);
  assert(reduce(F(bigD(ee,t1,pp)),pp)==reduce(10000*v*p,pp));
 };
 c(216931,108277,4772483,700133);c(5423,2415,37581391,10090429);
 std::set<unsigned long> all;
 for(unsigned long i=1;i<=10000;++i)if(b%i==0)all.insert(i);
 for(const unsigned long v:{44359425UL,5824975UL,15862275UL,16269825UL}){
   if(which==1 && v==16269825)break;
   for(unsigned long i=1;i*i<=v;++i)if(v%i==0){all.insert(i);all.insert(v/i);}
 }
 assert(all.size()==(which==1?1399:1438));
 std::cout<<"PASS exact order supports, changed origins and total "<<all.size()<<std::endl;
}
