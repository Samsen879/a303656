// Exact P1 holes on a frozen target interval, no residual factorization.
// Mathematical classification: small-prime valuation parity, plus explicit
// small split-prime square multiples. Uncompressed local interval sieve.
#include <algorithm>
#include <bit>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <utility>
#include <vector>
using U=uint64_t;using S=int64_t;
using Timer=std::chrono::steady_clock;
static U root(U n){U s=std::sqrt((long double)n);while(s && s>n/s)--s;while(s+1<=n/(s+1))++s;return s;}
static std::vector<U> primes(U n){std::vector<bool> bad(n+1);std::vector<U> out;for(U p=2;p<=n;++p)if(!bad[p]){out.push_back(p);if(p<=n/p)for(U x=p*p;x<=n;x+=p)bad[x]=1;}return out;}
struct Segment{U lo,hi;std::vector<U> atom;Segment(U a,U b):lo(a),hi(b),atom((b-a)/64+1,0){};void set(U x){U i=x-lo;atom[i>>6]|=1ULL<<(i&63);}U word(S i)const{if(i<0){if(i<=-64)return 0;return atom[0]<<(-i);}U j=U(i)>>6,s=U(i)&63;if(j>=atom.size())return 0;U ans=atom[j]>>s;if(s && j+1<atom.size())ans|=atom[j+1]<<(64-s);return ans;}};
int main(int argc,char**argv){
 if(argc!=4){std::cerr<<"usage: interval_p1 L U output_prefix\n";return 2;}
 U L=std::stoull(argv[1]),H=std::stoull(argv[2]);std::string prefix=argv[3];
 if(L<3 || L>H || H>100000000000000ULL || H-L>1000000000ULL)return 3;
 auto t0=Timer::now();auto elapsed=[&](){return std::chrono::duration<double>(Timer::now()-t0).count();};
 std::vector<U> p3,p5,w;for(U x=1;x<H;){p3.push_back(x);if(x>(H-1)/3)break;x*=3;}for(U x=1;x<H;){p5.push_back(x);if(x>(H-1)/5)break;x*=5;}
 for(U a:p3)for(U b:p5)if(a<H && b<H-a)w.push_back(a+b);
 std::sort(w.begin(),w.end());w.erase(std::unique(w.begin(),w.end()),w.end());
 std::vector<std::pair<U,U>> intervals;for(U v:w)if(v<H)intervals.push_back({L>v?L-v:1,H-v});
 std::sort(intervals.begin(),intervals.end());std::vector<std::pair<U,U>> merged;
 for(auto [a,b]:intervals){if(!merged.empty() && a<=merged.back().second+1)merged.back().second=std::max(merged.back().second,b);else merged.push_back({a,b});}
 U union_len=0;std::vector<Segment> seg;for(auto [a,b]:merged){union_len+=b-a+1;seg.emplace_back(a,b);}
 U bitmap_bytes=0;for(auto &s:seg)bitmap_bytes+=8*s.atom.size();
 std::cout<<"start L="<<L<<" U="<<H<<" weights="<<w.size()<<" segments="<<seg.size()<<" union_length="<<union_len<<" bitmap_bytes="<<bitmap_bytes<<std::endl;
 auto ps=primes(root(H));U B=1ULL<<23;std::vector<uint8_t> count(B);U zeroatoms=0;
 for(size_t j=0;j<seg.size();++j){auto &s=seg[j];for(U lo=s.lo;lo<=s.hi;){U hi=std::min(s.hi,lo+B-1),len=hi-lo+1;std::fill(count.begin(),count.begin()+len,0);
  for(U p:ps)if(p!=2 && p!=5){for(U q=p;q<=hi;){U first=((lo+q-1)/q)*q;for(U x=first;x<=hi;x+=q)++count[x-lo];
    if(q<=hi/p){U q2=q*p,first2=((lo+q2-1)/q2)*q2;for(U x=first2;x<=hi;x+=q2)--count[x-lo];}
    if(q>hi/p/p)break;q*=p*p;
  }}
  for(U i=0;i<len;++i)if(count[i]==0){U x=lo+i;U odd=x>>std::countr_zero(x);if((odd&3)==1){s.set(x);++zeroatoms;}}
  if(hi==s.hi)break;lo=hi+1;
 }
 if(j%8==0 || j+1==seg.size())std::cout<<"sieved_segments="<<j+1<<" seconds="<<elapsed()<<std::endl;
 }
 U repairs_seen=0,repairs_in_union=0;
 for(U p:ps)if(p%4==1 && p!=5)for(U e:{1ULL,2ULL,5ULL,10ULL}){U k=e*p;if(k>H)continue;U cap=root(H/k);for(U s=1;s<=cap;++s){U x=k*s*s;++repairs_seen;auto it=std::upper_bound(seg.begin(),seg.end(),x,[](U v,const Segment &r){return v<r.lo;});if(it!=seg.begin()){--it;if(x<=it->hi){it->set(x);++repairs_in_union;}}}}
 std::cout<<"repaired seconds="<<elapsed()<<" generated="<<repairs_seen<<" in_union="<<repairs_in_union<<std::endl;
 U width=H-L+1,nwords=(width+63)/64;std::vector<U> missing(nwords,~0ULL);if(width%64)missing.back()=(1ULL<<(width%64))-1;std::vector<uint32_t> active(nwords);std::iota(active.begin(),active.end(),0);
 for(size_t wi=0;wi<w.size();++wi){U v=w[wi],lo=L>v?L-v:1;auto it=std::upper_bound(seg.begin(),seg.end(),lo,[](U x,const Segment&s){return x<s.lo;});if(it==seg.begin())return 4;--it;if(it->hi<H-v)return 5;
  S offset=S(L)-S(v)-S(it->lo);size_t a=0;for(uint32_t i:active){missing[i]&=~it->word(offset+S(64ULL*i));if(missing[i])active[a++]=i;}active.resize(a);
  if((wi+1)%50==0 || wi+1==w.size())std::cout<<"weights="<<wi+1<<" active_words="<<a<<" seconds="<<elapsed()<<std::endl;
 }
 std::vector<U> holes;for(U i:active){U bits=missing[i];while(bits){holes.push_back(L+64*i+std::countr_zero(bits));bits&=bits-1;}}
 std::ofstream out(prefix+"_holes.txt");for(U n:holes)out<<n<<'\n';out.close();
 std::ofstream summary(prefix+"_summary.json");summary<<"{\n\"L\":"<<L<<",\n\"U\":"<<H<<",\n\"weight_count\":"<<w.size()<<",\n\"residual_segments\":"<<seg.size()<<",\n\"residual_union_length\":"<<union_len<<",\n\"atom_bitmap_bytes\":"<<bitmap_bytes<<",\n\"parity_zero_atoms\":"<<zeroatoms<<",\n\"small_prime_limit\":"<<root(H)<<",\n\"repairs_seen\":"<<repairs_seen<<",\n\"repairs_in_union\":"<<repairs_in_union<<",\n\"holes\":"<<holes.size()<<",\n\"elapsed_seconds\":"<<elapsed()<<"\n}\n";
 std::cout<<"DONE holes="<<holes.size()<<" seconds="<<elapsed()<<std::endl;
}
