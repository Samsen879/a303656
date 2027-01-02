// Here: bash code/restcross.sh
// Recompute each minimum from unrestricted joint residues. Discard rows and
// columns by inclusion-exclusion instead of filtering the primes 24 times.
#include <array>
#include <iostream>
#include <ctime>
#include <vector>
#include <algorithm>
#include <cstdint>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
constexpr int r[]={11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
constexpr int Q=16777216;
using Grid=array<U,24>;
struct Prime{int q;U weight;};
struct Batch{int l,h;U m;array<U,136> price;};
void require(bool b){if(!b)throw logic_error("restcross");}
Grid omit(const Grid&u){
    U all=0,col[6]={},row[4]={};
    for(int i=0;i<4;i++)for(int j=0;j<6;j++){
        U x=u[i*6+j];all+=x;row[i]+=x;col[j]+=x;
    }
    Grid y;
    for(int i=0;i<4;i++)for(int j=0;j<6;j++)
        y[6*i+j]=all-row[i]+u[i*6+j]-col[j];
    return y;
}
int main(){
    vector<Batch> groups;
    Batch b;
    while(cin>>b.l>>b.h>>b.m){
        for(auto&x:b.price)cin>>x;
        require(bool(cin));groups.push_back(b);
    }
    require(groups.size()==942);
    vector<uint8_t> composite(Q+1);
    vector<Prime> ps;
    B v=B(1)<<84;
    for(int p=2;p<=Q;p++)if(!composite[p]){
        if(p<4096)for(int j=p*p;j<=Q;j+=p)composite[j]=1;
        if(p<101)continue;
        if(p>=10007)ps.push_back({p,U((v>>14)/p/p)});
        v=v*(p-2)/p;
    }
    int start[21],stride=1;
    for(int i=0;i<21;i++){start[i]=stride;stride+=r[i]-1;}
    size_t tests=0;
    for(int j=5;j<21;j++){
        int l=r[j];
        vector<Grid> H((l-1)*stride);
        auto add=[&](const Prime&p){
            int k=(p.q%5-1)*6+p.q%7-1;
            Grid*ptr=&H[(p.q%l-1)*stride];ptr[0][k]+=p.weight;
            for(int i=0;i<21;i++)if(i!=j)
                ptr[start[i]+p.q%r[i]-1][k]+=p.weight;
        };
        int z=int(ps.size())-1;
        for(auto&g:groups){
            require(z>=0&&ps[z].q==g.h);
            auto fill=[&](){
                while(z>=0&&ps[z].q>g.l)add(ps[z--]);
                require(z>=0&&ps[z].q==g.l);
                add(ps[z--]);
            };
            if(g.h==g.l)fill();
            U best[21];for(auto&x:best)x=UINT64_MAX;
            for(int h=1;h<l;h++){
                const Grid*row=H.data()+(h-1)*stride;
                Grid ok=omit(row[0]);for(auto&x:ok)x*=2;
                for(int i=0;i<21;i++){
                    if(i!=j){
                        Grid lost{};
                        for(int e=0;e<r[i]-1;e++){
                            auto x=omit(row[start[i]+e]);
                            for(int k=0;k<24;k++)lost[k]=max(lost[k],x[k]);
                        }
                        for(int k=0;k<24;k++)ok[k]-=min(ok[k],lost[k]*(i<5?2:1));
                    }
                    if(i>=j)best[i]=min(best[i],*min_element(ok.begin(),ok.end()));
                }
            }
            for(int i=j;i<21;i++){
                require(g.price[(i-5)*(i-4)/2+j-5]==best[i]);
                tests++;
            }
            if(g.h!=g.l)fill();
        }
        require(z==-1);
        cerr<<l<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"primes, batches, checked "<<ps.size()<<" "<<groups.size()<<" "<<tests<<" PASS\n";
}
