#include <gmpxx.h>
#include <vector>
#include <cassert>
#include <cstdlib>
#include <iostream>
using Z=mpz_class;
using V=std::vector<Z>;
Z power_exact(unsigned long b,unsigned long n){Z x;mpz_ui_pow_ui(x.get_mpz_t(),b,n);return x;}
const Z N=power_exact(3,540)+power_exact(5,270)-power_exact(3,113)-power_exact(5,200)+7986363;
const unsigned long J=441UL*39929;
const Z C=N/J;
Z mod(const Z &x) {Z r;mpz_mod(r.get_mpz_t(),x.get_mpz_t(),C.get_mpz_t());return r;}
Z inv(const Z &a) {Z b;assert(mpz_invert(b.get_mpz_t(),a.get_mpz_t(),C.get_mpz_t())==1);return b;}
Z power(Z x,unsigned long n){Z r;mpz_powm_ui(r.get_mpz_t(),x.get_mpz_t(),n,C.get_mpz_t());return r;}
constexpr size_t slot=216;
Z pack(V const &f){
 std::vector<unsigned char> bytes(slot*f.size());
 size_t n=0; assert(8*slot>2*mpz_sizeinbase(C.get_mpz_t(),2)+18);
 for(size_t i=0;i<f.size();++i){
   assert(f[i]>=0&&f[i]<C);
   mpz_export(bytes.data()+slot*i,&n,-1,1,0,0,f[i].get_mpz_t());
   assert(n<=slot);
 }
 Z v;mpz_import(v.get_mpz_t(),bytes.size(),-1,1,0,0,bytes.data());return v;
}
V shift(V const &f,unsigned long a,unsigned long d,size_t h,V const &IF){
 size_t n=f.size()-1;
 V ts(n+h),pref(n+h+1);pref[0]=1;
 for(size_t j=0;j<ts.size();++j){
    ts[j]=mod(Z(a)+Z(d)*(Z(j)-n));
    pref[j+1]=mod(pref[j]*ts[j]);
 }
 Z suffix=inv(pref.back());
 V ti(n+h);
 for(size_t j=ts.size();j-->0;){
    ti[j]=mod(suffix*pref[j]); suffix=mod(suffix*ts[j]);
 }
 V v(n+1);
 for(size_t i=0;i<=n;++i){
    v[i]=mod(f[i]*IF[i]*IF[n-i]);
    if((n-i)%2) v[i]=mod(-v[i]);
 }
 Z z=pack(v)*pack(ti);
 std::vector<unsigned char> bytes(slot*(v.size()+ti.size()));
 size_t out=0;mpz_export(bytes.data(),&out,-1,1,0,0,z.get_mpz_t());
 assert(out<=bytes.size());
 Z scale=mod(pref[n+1]*inv(power(Z(d),n)));
 V s(h);
 for(size_t j=0;j<h;++j){
    Z y;mpz_import(y.get_mpz_t(),slot,-1,1,0,0,bytes.data()+slot*(n+j));
    s[j]=mod(y*scale);
    if(j+1<h)scale=mod(scale*ts[n+j+1]*ti[j]);
 }
 return s;
}
int main(int argc,char**argv){
 unsigned long k=argc==1?17:std::strtoul(argv[1],nullptr,10);
 assert(k>=1&&k<=17);
 unsigned long K=1UL<<k;
 assert(N%J==0 && mpz_sizeinbase(C.get_mpz_t(),2)==832 && C%4==1);
 V IF(K+1); Z fac=1;
 for(size_t i=1;i<=K;++i)fac=mod(fac*i);
 IF[K]=inv(fac);
 for(size_t i=K;i>0;--i) IF[i-1]=mod(IF[i]*i);
 V f{3,4*K+3};
 size_t n=1;
 while(n<K) {
    V tail=shift(f,n+1,1,n,IF), shifted=shift(f,n,K,2*n+1,IF);
    f.insert(f.end(),tail.begin(),tail.end());
    for(size_t j=0;j<f.size();++j)f[j]=mod(f[j]*shifted[j]);
    n*=2;
 }
 Z answer=1,g;
 for(size_t j=0;j<K;++j)answer=mod(answer*f[j]);
 if(k<=10) {
    Z direct=1;
    for(unsigned long j=0;j<K*K;++j)direct=mod(direct*(4*j+3));
    assert(answer==direct);
 }
 mpz_gcd(g.get_mpz_t(),answer.get_mpz_t(),C.get_mpz_t());
 assert(g==1);
 std::cout<<"K="<<K<<", product residue="<<answer<<", gcd="<<g<<std::endl;
}