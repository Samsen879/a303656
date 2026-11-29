// Independent no-factorization census: small-prime parity, packed primitive
// classes, then target blocks. No simultaneous 4GB counter + 2.5GB atom map.
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <iostream>
#include <vector>
using U=uint64_t;using B=uint8_t;
static const int RES[4]={1,9,13,17};
static int slot[20];
U class_count(U n){U z=4*(n/20);for(int r:RES)z+=(n%20>=U(r));return z;}
U index_of(U m){return (m/20)*4+slot[m%20];}
U integer_of(U i){return (i/4)*20+RES[i%4];}
int main(int argc,char **argv){
 if(argc!=3)return 2;U N=std::stoull(argv[1]);if(N<3 || N>20000000000ULL)return 2;
 std::fill(slot,slot+20,-1);for(int k=0;k<4;++k)slot[RES[k]]=k;
 auto t0=std::chrono::steady_clock::now();auto cpu0=std::clock();auto sec=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();};
 U S=std::sqrt((long double)N);while((S+1)*(S+1)<=N)++S;while(S*S>N)--S;
 U M=class_count(N),words=N/64+1,pwords=(M+63)/64,BLOCK=1ULL<<20;
 U peak=std::max({M+8*pwords,8*(words+pwords),8*words+12*BLOCK});
 if(peak>4800000000ULL)return 3;
 std::cout<<"start N="<<N<<" planned_main_buffer_peak_bytes="<<peak<<std::endl;
 std::vector<B> small(S+1,1);small[0]=small[1]=0;std::vector<U> primes;
 for(U p=2;p<=S;++p)if(small[p]){primes.push_back(p);if(p*p<=S)for(U m=p*p;m<=S;m+=p)small[m]=0;}
 std::vector<B> count(M,0);
 auto update=[&](U q,int delta){
  int inv=0;while((q%20)*inv%20!=1)++inv;
  for(int a=0;a<4;++a){U k=(U(RES[a])*inv)%20,m=q*k;if(m>N)continue;U start=index_of(m),step=4*q;
   if(delta>0){for(U i=start;i<M;i+=step)++count[i];}
   else{for(U i=start;i<M;i+=step)--count[i];}
  }
 };
 for(U p:primes)if(p!=2 && p!=5){for(U q=p;q<=N;){update(q,1);if(q<=N/p)update(q*p,-1);if(q>N/p/p)break;q*=p*p;}}
 double sieve_s=sec();std::cout<<"parity_sieve_finished seconds="<<sieve_s<<std::endl;
 U repaired=0;
 for(U p:primes)if(p%4==1 && p!=5){
  U maxs=std::sqrt((long double)(N/p));while((maxs+1)*(maxs+1)<=N/p)++maxs;while(maxs*maxs>N/p)--maxs;
  for(U s=1;s<=maxs;s+=2)if(s%5){U i=index_of(p*s*s);if(count[i]!=1)return 4;++repaired;count[i]=0;}
 }
 std::vector<U> primitive(pwords,0);U primitive_count=0;
 for(U i=0;i<M;++i)if(count[i]==0){primitive[i>>6]|=1ULL<<(i&63);++primitive_count;}
 std::vector<B>().swap(count);double packed_s=sec();
 std::cout<<"primitive_packed_and_counter_freed seconds="<<packed_s<<std::endl;
 std::vector<U> atom(words,0);std::vector<U> scales;
 for(U a=1;a<=N;){for(U b=1;b<=N/a;){scales.push_back(a*b);if(b>N/a/5)break;b*=5;}if(a>N/2)break;a*=2;}
 for(U t:scales){U cnt=class_count(N/t),nw=(cnt+63)/64;
  for(U j=0;j<nw;++j){U z=primitive[j];if(j+1==nw && cnt%64)z&=(1ULL<<(cnt%64))-1;
   while(z){U i=j*64+__builtin_ctzll(z),r=integer_of(i)*t;atom[r>>6]|=1ULL<<(r&63);z&=z-1;}
  }
 }
 std::vector<U>().swap(primitive);U atoms=0;for(U x:atom)atoms+=__builtin_popcountll(x);double atoms_s=sec();
 std::cout<<"atom_bitmap_finished count="<<atoms<<" seconds="<<atoms_s<<std::endl;
 std::vector<U> p3,p5,w;for(U p=1;p<N;){p3.push_back(p);if(p>(N-1)/3)break;p*=3;}for(U p=1;p<N;){p5.push_back(p);if(p>(N-1)/5)break;p*=5;}
 for(U a:p3)for(U b:p5)if(a+b<N)w.push_back(a+b);std::sort(w.begin(),w.end());w.erase(std::unique(w.begin(),w.end()),w.end());
 std::vector<U> holes,missing;missing.reserve(BLOCK);std::vector<uint32_t> active;active.reserve(BLOCK);U blocks=0,maxactive=0;
 for(U base=0;base<words;base+=BLOCK){U len=std::min(BLOCK,words-base);missing.assign(len,~0ULL);active.clear();
  if(base==0)missing[0]&=~7ULL;if(base+len==words && N%64!=63)missing.back()&=(1ULL<<(N%64+1))-1;
  for(size_t wi=0;wi<w.size();++wi){U shift=w[wi],q=shift/64,s=shift%64;if(q>=base+len)break;
   auto shifted=[&](U j){U z=0;if(j>=q)z=atom[j-q]<<s;if(s && j>q)z|=atom[j-q-1]>>(64-s);return z;};
   if(wi<80){U first=q>base?q-base:0;for(U i=first;i<len;++i)if(missing[i])missing[i]&=~shifted(base+i);}
   else if(wi==80){for(U i=0;i<len;++i)if(missing[i]){missing[i]&=~shifted(base+i);if(missing[i])active.push_back(i);}maxactive=std::max(maxactive,U(active.size()));}
   else {size_t out=0;for(uint32_t i:active){missing[i]&=~shifted(base+i);if(missing[i])active[out++]=i;}active.resize(out);if(active.empty())break;}
  }
  for(U i=0;i<len;++i){U z=missing[i];while(z){holes.push_back((base+i)*64+__builtin_ctzll(z));z&=z-1;}}++blocks;
 }
 double wall=sec(),cpu=double(std::clock()-cpu0)/CLOCKS_PER_SEC;
 std::ofstream hs(std::string(argv[2])+"_holes.txt");for(U n:holes)hs<<n<<'\n';hs.close();
 std::ofstream js(std::string(argv[2])+".json");js<<"{\n\"algorithm\":\"compressed small-prime parity; packed primitive classes; exact target blocks\",\n\"bound\":"<<N<<",\n\"main_buffers_peak_bound_bytes\":"<<peak<<",\n\"small_prime_limit\":"<<S<<",\n\"compressed_count_entries\":"<<M<<",\n\"small_prime_count\":"<<primes.size()<<",\n\"repaired_count\":"<<repaired<<",\n\"primitive_P1_count\":"<<primitive_count<<",\n\"P1_count\":"<<atoms<<",\n\"distinct_weight_count\":"<<w.size()<<",\n\"target_blocks\":"<<blocks<<",\n\"max_active_local_words\":"<<maxactive<<",\n\"hole_count\":"<<holes.size()<<",\n\"sieve_seconds\":"<<sieve_s<<",\n\"packed_seconds\":"<<packed_s<<",\n\"atoms_seconds\":"<<atoms_s<<",\n\"wall_seconds\":"<<wall<<",\n\"cpu_seconds\":"<<cpu<<"\n}\n";
 std::cout<<"DONE N="<<N<<" P1="<<atoms<<" holes="<<holes.size()<<" blocks="<<blocks<<" wall_seconds="<<wall<<" cpu_seconds="<<cpu<<std::endl;
}
