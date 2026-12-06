// g++ -O3 -std=c++17 verify_costs512.cpp -o verify_costs512 && ./verify_costs512
// Exact infinite-CRT-class costs; no claim of a minimum finite address depth.
#include <array>
#include <vector>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <algorithm>
using Mask=std::array<uint64_t,8>;
constexpr int J=512;
std::vector<int> primes;
std::vector<std::vector<Mask>> masks;
int target,depthmax;
uint64_t nodes,leaves;
void check(bool b){if(!b)throw std::runtime_error("certificate failed");}
bool isprime(int p){if(p<2)return false;for(int d=2;d*d<=p;++d)if(p%d==0)return false;return true;}
Mask unite(Mask a,const Mask&b){for(int i=0;i<8;++i)a[i]|=b[i];return a;}
int size(const Mask&a){int n=0;for(auto w:a)n+=__builtin_popcountll(w);return n;}
int gain(const Mask&a,const Mask&u){int n=0;for(int i=0;i<8;++i)n+=__builtin_popcountll(a[i]&~u[i]);return n;}
int valuation(int j,int b,int p){int64_t z=int64_t(j)-b;if(!z)return -1;int e=0;while(z%p==0){z/=p;++e;}return e;}
// Search every completion whose elementary marginal-capacity bound reaches target.
bool possible(const Mask&u,std::vector<int> todo,int depth){
 ++nodes;depthmax=std::max(depthmax,depth);int upper=size(u);
 std::vector<int> cap;std::vector<std::vector<int>> gains;
 for(int k:todo){std::vector<int>a;int c=0;for(auto&s:masks[k]){int m=gain(s,u);a.push_back(m);c=std::max(c,m);}cap.push_back(c);gains.push_back(a);upper+=c;}
 if(upper<target){++leaves;return false;}if(todo.empty())return true;
 int slack=upper-target,at=-1,least=100000;
 for(int i=0;i<int(todo.size());++i){int n=0;for(int g:gains[i])n+=g>=cap[i]-slack;if(n<least){least=n;at=i;}}
 int k=todo[at];todo.erase(todo.begin()+at);
 for(int r=0;r<int(masks[k].size());++r)if(gains[at][r]>=cap[at]-slack)
  if(possible(unite(u,masks[k][r]),todo,depth+1))return true;
 return false;
}
// mode 0: all odd valuations; 1: only valuation 1 at 7; 2: only valuation 1 at 11.
void prove_bound(int mode){
 masks.clear();nodes=leaves=0;depthmax=0;target=mode?321:322;
 for(int p:primes){std::vector<Mask>v;
  int n=p==7?(mode==1?49:343):p==11?(mode==2?121:512):p;
  for(int r=0;r<n;++r){Mask a{};for(int j=0;j<J;++j){bool h=(j-r)%p==0;
   if(p==7)h=h&&((j-r)%49!=0||(mode!=1&&(j-r)%343==0));
   if(p==11)h=h&&((j-r)%121!=0||(mode!=2&&j==r));
   if(h)a[j/64]|=uint64_t(1)<<(j%64);}v.push_back(a);}masks.push_back(v);
 }
 std::vector<int>todo;for(int k=2;k<50;++k)todo.push_back(k);
 int n7=masks[0].size(),n11=masks[1].size();
 for(int r=0;r<n7;++r){int rr=(511-r)%n7;if(r>rr)continue;
  for(int s=0;s<n11;++s){int ss=(511-s)%n11;if(r==rr&&s>ss)continue;
   check(!possible(unite(masks[0][r],masks[1][s]),todo,2));}}
 if(mode==0)check(nodes==415491&&leaves==267187&&depthmax==21);
 std::cout<<"mode="<<mode<<" C<="<<target-1<<" nodes="<<nodes<<" leaves="<<leaves<<" depth="<<depthmax<<"\n";
}
int main(){
 for(int p=7;p<J;p+=4)if(isprime(p))primes.push_back(p);check(primes.size()==50);
 const int beta[50]={708,1728,177,23,92,232,551,562,78,573,1,584,542,606,637,563,584,617,566,584,661,641,639,666,688,705,733,760,683,743,731,766,720,756,720,753,766,837,821,892,899,931,904,930,955,972,984,1002,1007,656};
 Mask covered{};
 for(int i=0;i<50;++i)for(int j=0;j<J;++j){int e=valuation(j,beta[i],primes[i]);
  if(e>0&&e%2){check(e<(i<2?4:2));covered[j/64]|=uint64_t(1)<<(j%64);}}
 check(size(covered)==321);check(valuation(22,708,7)==3&&valuation(71,708,7)==2);
 int p=503,count=50;
 for(int j=0;j<J;++j)if(!(covered[j/64]>>(j%64)&1)){
  do{p+=4;}while(!isprime(p));check(p>=J);int b=j+p;
  for(int t=0;t<J;++t)check((valuation(t,b,p)==1)==(t==j));
  covered[j/64]|=uint64_t(1)<<(j%64);++count;
 }
 check(size(covered)==512&&count==241&&p==3371);
 std::cout<<"positive: small union=321, all 512 covered, first 241 primes, last=3371\n";
 for(int mode=0;mode<3;++mode)prove_bound(mode);
 // Each used prime needs precision >=2. Missing high valuation at 7 or 11
 // requires >=242 primes. Pi_242/Pi_241=3391>77, excluding that cost tradeoff.
 do{p+=4;}while(!isprime(p));check(p==3391&&p>77);
 std::cout<<"PASS R_odd(512)=Pi_241; K_odd(512)=(77*Pi_241)^2\n";
}
