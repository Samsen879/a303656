// From here: bash code/rest.sh
// For each suffix and every initial segment of 29,...,97, bound additional exclusions.
#include <algorithm>
#include <array>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint64_t;using B=__uint128_t;
constexpr int Q=1<<24;
constexpr int primes[]={5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
constexpr int cut[]={401,601,1009,2003,3001,4001,10007,30011,100003};
constexpr int n=23,r=7;
struct Atom{U lo;uint8_t p[n];};
using Vector=array<U,n>;
struct Batch{int l,h;U upper;vector<Atom>w;array<Vector,n> best;};
void check(bool ok){if(!ok)throw logic_error("rest");}
int main(){
    vector<bool> sieve(Q);
    vector<Batch> g;
    B a=B(1)<<84,b=a;U total=0;
    for(int p=3;p<Q;p+=2)if(!sieve[p]){
        if(p<Q/p)for(int i=p*p;i<Q;i+=p+p)sieve[i]=true;
        if(p<101)continue;
        U x=p<401?48:p<1001?30:p<3001?80:p<9974?24:1;
        U y=p>=9974?1:p>=1001&&p<3001?69:23;
        U den=U(p)*p*y*(1<<14);
        U lo=a*x/den,hi=(b*x+den-1)/den;
        total+=hi;
        a=a*(p-2)/p;b=(b*(p-2)+p-1)/p;
        if(p<10007)continue;
        if(g.empty()||U(p)*128>U(g.back().l)*129||binary_search(begin(cut),end(cut),p)){
            g.push_back({p,p,0,{},{}});
            for(auto& v:g.back().best)v.fill(UINT64_MAX);
        }
        Atom t;t.lo=lo;
        for(int j=0;j<n;j++)t.p[j]=p%primes[j];
        g.back().upper+=hi;g.back().h=p;g.back().w.push_back(t);
    }
    check(total==3250096581382668732ULL&&(a>>49)==2698664226);
    U high=0;
    for(auto&t:g)high+=t.upper;
    check(high<(U(1)<<57));
    cerr<<"batches "<<g.size()<<" upper "<<high<<endl;
    int stride=1,at[n]={};
    for(int j=2;j<n;j++){at[j]=stride;stride+=primes[j];}
    for(int l=r;l<n;l++){
        int el=primes[l];
        vector<U> entries(el*stride);
        for(int i=1;i<=4;i++)for(int j=1;j<=6;j++){
            fill(entries.begin(),entries.end(),0);
            for(auto it=g.rbegin();it!=g.rend();it++){
                auto put=[&](){
                    for(auto&t:it->w)if(t.p[0]!=i&&t.p[1]!=j){
                        U* z=entries.data()+stride*t.p[l];
                        z[0]+=t.lo;
                        for(int k=2;k<n;k++)z[at[k]+t.p[k]]+=t.lo;
                    }
                };
                bool one=it->w.size()==1;
                if(one)put();
                for(int h=1;h<el;h++){
                    U* z=entries.data()+stride*h;
                    U credit=2*z[0],loss=0;
                    for(int k=2;k<n;k++){
                        if(k!=l){
                            U* y=z+at[k];
                            loss+=(k<r?2:1)*(*max_element(y+1,y+primes[k]));
                        }
                        if(k>=l){
                            U&v=it->best[l][k];
                            v=min(v,credit>loss?credit-loss:0);
                        }
                    }
                }
                if(!one)put();
            }
        }
        cerr<<"prime "<<el<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    for(auto it=g.rbegin();it!=g.rend();it++){
        cout<<it->l<<" "<<it->h<<" "<<it->upper;
        for(int k=r;k<n;k++)for(int l=r;l<=k;l++)cout<<" "<<it->best[l][k];
        cout<<"\n";
    }
}
