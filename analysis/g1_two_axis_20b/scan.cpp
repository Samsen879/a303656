#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <tuple>
#include <vector>
using u64 = uint64_t;
using Clock = std::chrono::steady_clock;
static const auto started=Clock::now();
static double elapsed(){return std::chrono::duration<double>(Clock::now()-started).count();}
static void tick(const std::string &s){std::cerr<<elapsed()<<" s "<<s<<"\n";}
static u64 isqrt(u64 n){u64 a=std::sqrt((long double)n);while((a+1)<=n/(a+1))++a;while(a && a>n/a)--a;return a;}
struct Bits{
 std::vector<u64> a; u64 n;
 Bits(u64 n):a(n/64+1,0),n(n){}
 void set(u64 i){a[i/64]|=u64(1)<<(i%64);}
 bool get(u64 i)const{return i<=n && ((a[i/64]>>(i%64))&1);}
 u64 count()const{u64 z=0;for(auto v:a)z+=std::popcount(v);return z;}
};
static std::vector<uint32_t> smallprimes(u64 n){
 std::vector<bool> c(n+1); std::vector<uint32_t> p;
 for(u64 i=2;i<=n;i++){if(!c[i]){p.push_back(i);if(i<=n/i)for(u64 j=i*i;j<=n;j+=i)c[j]=true;}}
 return p;
}
static void addkernel(Bits &b,u64 q){
 for(u64 m:{u64(1),u64(2),u64(5),u64(10)}){
  if(q>b.n/m)break;
  u64 k=q*m,lim=b.n/k;
  for(u64 s=1;s<=lim/s;s++)b.set(k*s*s);
 }
}
static void make_p1(Bits &p1){
 addkernel(p1,1); auto ps=smallprimes(isqrt(p1.n));
 constexpr u64 W=1<<20; std::vector<uint8_t> c(W);
 u64 total=0;
 for(u64 lo=3;lo<=p1.n;lo+=2*W){
  u64 ct=std::min(W,(p1.n-lo)/2+1), hi=lo+2*(ct-1);
  std::fill(c.begin(),c.begin()+ct,0);
  for(u64 p:ps){if(p==2)continue;if(p>hi/p)break;u64 a=std::max(p*p,((lo+p-1)/p)*p);if(!(a&1))a+=p;
   for(u64 x=a;x<=hi;x+=2*p)c[(x-lo)/2]=1;
  }
  for(u64 j=(lo%4==1?0:1);j<ct;j+=2)if(!c[j]){u64 q=lo+2*j;if(q!=5){addkernel(p1,q);++total;}}
 }
 tick("P1 generation complete; split primes excluding5="+std::to_string(total)+" count="+std::to_string(p1.count()));
}
struct Label{u64 t;uint16_t c,d;};
static std::vector<Label> labels(u64 n){
 std::vector<Label> a;
 u64 x=1;for(unsigned c=0;x<n;c++){
  u64 y=1;for(unsigned d=0;y<n-x;d++){
   a.push_back({x+y,(uint16_t)c,(uint16_t)d});if(y>(n-x-1)/5)break;y*=5;
  }if(x>(n-1)/3)break;x*=3;
 }
 std::sort(a.begin(),a.end(),[](auto x,auto y){return std::tie(x.t,x.c,x.d)<std::tie(y.t,y.c,y.d);});
 a.erase(std::unique(a.begin(),a.end(),[](auto x,auto y){return x.t==y.t;}),a.end());return a;
}
static std::vector<u64> missing_p1(const Bits &p1,const std::vector<Label>& ws){
 size_t len=p1.a.size();std::vector<u64> miss(len,~u64(0));
 miss[0]&=~u64(7); if(p1.n%64!=63)miss.back()&=(u64(1)<<(p1.n%64+1))-1;
 std::vector<uint32_t> active;active.reserve(len);for(size_t i=0;i<len;i++)if(miss[i])active.push_back(i);
 for(size_t k=0;k<ws.size();k++){
  u64 delta=ws[k].t, d=delta/64,s=delta%64;size_t a=0;
  for(uint32_t i:active){
   if(i>=d){size_t j=i-d;u64 v=p1.a[j]<<s;if(s && j)v|=p1.a[j-1]>>(64-s);miss[i]&=~v;}
   if(miss[i])active[a++]=i;
  }active.resize(a);
  if(k<5 || (k+1)%25==0 || k+1==ws.size())tick("label "+std::to_string(k+1)+"/"+std::to_string(ws.size())+" t="+std::to_string(delta)+" activewords="+std::to_string(a));
 }
 std::vector<u64> out;for(auto i:active){u64 v=miss[i];while(v){unsigned b=std::countr_zero(v);out.push_back(64*u64(i)+b);v&=v-1;}}
 return out;
}
static bool twosquare(u64 n,u64 &a,u64 &b){
 a=0;b=isqrt(n);while(a<=b){u64 z=a*a+b*b;if(z==n)return true;if(z<n)++a;else --b;}return false;
}
static bool gcd_certificate(u64 n,const Bits &p1,const std::vector<Label>& all,std::ofstream &cert,u64 max_h,bool require_h_p1){
 std::vector<Label> w;for(auto z:all)if(z.t<n)w.push_back(z);else break;
 for(auto l:w){u64 r=n-l.t;
  for(auto m:w){if(l.t==m.t)continue;u64 R=n-m.t,h=std::gcd(r,R);if(h<=1 || h>=std::min(r,R) || !p1.get(r/h))continue;
   if((max_h && h>max_h) || (require_h_p1 && !p1.get(h)))continue;
   u64 a,b;if(!twosquare(h,a,b))continue;
   cert<<n<<","<<l.c<<","<<l.d<<","<<m.c<<","<<m.d<<","<<r<<","<<R<<","<<h<<","<<a<<","<<b<<","<<(r/h)<<"\n";return true;
  }
 }return false;
}
int main(int argc,char**argv){
 if(argc<3){std::cerr<<"usage: scan bound output_prefix [max_h=0] [require_h_p1=0]\n";return 2;}
 u64 N=std::stoull(argv[1]);std::string prefix=argv[2];if(N<3 || N/64>UINT32_MAX){std::cerr<<"unsupported bound\n";return 2;}
 u64 max_h=argc>3?std::stoull(argv[3]):0;bool require_h_p1=argc>4?std::stoi(argv[4])!=0:false;
 Bits p1(N);make_p1(p1);auto ws=labels(N);tick("distinct labels="+std::to_string(ws.size()));
 auto holes=missing_p1(p1,ws);tick("P1 missing count="+std::to_string(holes.size()));
 std::ofstream hf(prefix+"_p1_misses.txt");for(auto n:holes)hf<<n<<"\n";hf.close();
 std::ofstream cf(prefix+"_gcd_certificates.csv");cf<<"n,c,d,C,D,r,R,h,a,b,quotient\n";
 std::ofstream uf(prefix+"_unresolved.txt");size_t failed=0;
 for(auto n:holes)if(!gcd_certificate(n,p1,ws,cf,max_h,require_h_p1)){++failed;uf<<n<<"\n";tick("no simple gcd cert n="+std::to_string(n));}
 cf.close();uf.close();
 std::ofstream out(prefix+"_summary.json");out<<"{\n\"bound\":"<<N<<",\n\"p1_count\":"<<p1.count()<<",\n\"distinct_labels\":"<<ws.size()<<",\n\"p1_missing_count\":"<<holes.size()<<",\n\"first_p1_miss\":"<<(holes.empty()?0:holes.front())<<",\n\"last_p1_miss\":"<<(holes.empty()?0:holes.back())<<",\n\"simple_gcd_unresolved\":"<<failed<<",\n\"max_h\":"<<max_h<<",\n\"require_h_p1\":"<<(require_h_p1?"true":"false")<<",\n\"wall_seconds\":"<<elapsed()<<",\n\"cpu_seconds\":"<<double(clock())/CLOCKS_PER_SEC<<"\n}\n";
 tick("DONE simple gcd unresolved="+std::to_string(failed));
}
