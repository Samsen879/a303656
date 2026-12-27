// Here: bash code/blocked.sh
// One-sided cumulative mask for qd at every prime top q in (97, 2^24].
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <stdexcept>
#include <vector>
#include <string>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
constexpr int Q=1<<24, R=15015, W=70, H=84;
constexpr int START[]={101,151,251,401,601,1009,2003,4001,10007,30011,100003};
constexpr int nstarts=int(sizeof(START)/sizeof(int));
struct Block{int lo,hi;U all=0;vector<pair<int,U>> amount;};
struct Bound{int bound=1000,wit=0,first=0;};
using Row=array<array<Bound,4>,R+1>;
static Row results[nstarts];
void check(bool x){if(!x)throw logic_error("blocked");}
B ceilb(B x,B y){return x/y+bool(x%y);}
int main(int argc,char** argv){
 bool curve=argc>1;
 check(!curve||(argc==2&&std::string(argv[1])=="curve"));
 vector<bool> comp(Q);
 B lower=B(1)<<H,upper=lower, total=0;
 vector<Block> groups;
 for(int p=3;p<Q;p+=2)if(!comp[p]){
    if(p<Q/p)for(int t=p*p;t<Q;t+=p+p)comp[t]=true;
    if(p<=97)continue;
    if(groups.empty()||p<=2048||U(p)*128>U(groups.back().lo)*129||
       binary_search(begin(START),end(START),p))groups.push_back({p,p,0,{}});
    auto&g=groups.back();g.hi=p;
    B den=(B(p)*p)<<(H-W);
    bool early=curve&&p<401;
    U l=(lower*(early?8:1))/(den*(early?5:1));B u=ceilb(upper*(early?8:1),den*(early?5:1));
    total+=u;check(total<(B(1)<<64)&&l>0&&l<=u);
    g.all+=U(u);g.amount.push_back({p%R,l});
    lower=lower*(p-2)/p;upper=ceilb(upper*(p-2),p);
 }
 const U credit=lower>>(H-W+35);
 check(credit>0&&total+credit<(B(1)<<64)&&groups[0].lo==101);
 printf("Q %d groups %zu price %llu credit %llu\n",Q,groups.size(),
        (unsigned long long)total,(unsigned long long)credit);
 vector<int> id;
 for(int i=1;i<=R;i++)if(R%i==0)id.push_back(i);
 vector<U> mass(R),aux(R),tmp(R);
 U tail=0,sum=0;
 for(auto it=groups.rbegin();it!=groups.rend();it++){
    auto&g=*it;
    bool single=g.amount.size()==1;
    if(single)for(auto [r,w]:g.amount)mass[r]+=w;
    tail+=g.all;
    // Convert the mass on q mod R, one CRT coordinate at a time, to the
    // mass passing all primality tests at 7,11,13 for each d mod R.
    aux=mass;
    for(int p:{7,11,13}){
       int h=R/p;
       for(int i=0;i<h;i++){
         U s=0;int pos[13]={};
         for(int a=i;a<R;a+=h){s+=aux[a];pos[a%p]=a;}
         tmp[pos[0]]=s;
         for(int t=1;t<p;t++){
           int k=1;
           while((2*t*k+1)%p!=0)k++;
           tmp[pos[t]]=s-aux[pos[k]];
         }
       }
       aux.swap(tmp);
    }
    if(single)for(auto [r,w]:g.amount)sum+=w;
    static array<array<pair<U,int>,4>,R+1> best;
    if(curve)for(int d:id)best[d].fill({UINT64_MAX,0});
    for(int i=0;i<R/15;i++){
      int pos[15];
      for(int a=i;a<R;a+=R/15)pos[a%15]=a;
      for(int b=0;b<15;b++){
        int d=pos[b],u=gcd(d,R);
        U pay[4]={};
        for(int k=1;k<15;k++)if(gcd(k,15)==1){
          int t=2*b*k+1;
          if(gcd(t,15)>1)continue;
          int v=2*(t%3==1)+(t%5==2||t%5==3);
          for(int c=1;c<=3;c++)if(__builtin_parity(v&c))pay[c]+=aux[pos[k]];
        }
        for(int c=1;c<=3;c++){
          check(pay[c]<=sum);
          if(curve){best[u][c]=min(best[u][c],make_pair(sum-pay[c]+credit,d));continue;}
          int b0=min(B(1000),1000*B(sum-pay[c]+credit)/tail);
          for(int j=0;j<nstarts&&START[j]<=g.lo;j++){
            auto&t=results[j][u][c];
            if(t.bound>b0)t={b0,d,g.lo};
          }
        }
      }
    }
    if(curve){
      printf("%d %d %llu",g.lo,g.hi,(unsigned long long)g.all);
      for(int d:id)for(int c=1;c<=3;c++){
        auto [b,r]=best[d][c];check(b!=UINT64_MAX);
        printf(" %llu %d",(unsigned long long)b,r);
      }
      puts("");
    }
    if(!single)for(auto [r,w]:g.amount)mass[r]+=w,sum+=w;
    check(sum<=tail);
 }
 check(total==tail);
 if(curve)return 0;
 printf("start,gcd,b1,d1,q1,b2,d2,q2,b3,d3,q3\n");
 for(int j=0;j<nstarts;j++)for(int t:id){
    printf("%d,%d",START[j],t);
    for(int c=1;c<=3;c++){
      auto x=results[j][t][c];printf(",%d,%d,%d",x.bound,x.wit,x.first);
    }
    puts("");
 }
}
