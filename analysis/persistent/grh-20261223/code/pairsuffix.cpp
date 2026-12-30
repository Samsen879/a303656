// Here: bash code/pairsuffix.sh 20 15015
// Lower endpoints for every suffix and every unit class.
#include <iostream>
#include <numeric>
#include <vector>
#include <cstdint>
#include <cassert>
#include <cstdlib>
#include <algorithm>
#include <ctime>
using namespace std;
using U=uint64_t;
constexpr U scale=U(1)<<60;
int main(int argc,char** argv){
    assert(argc==3);
    int H=atoi(argv[1]),R=atoi(argv[2]);
    assert(H>=12&&H<=22&&15015%R==0&&R%15==0);
    int Q=1<<H,K=R/3;
    vector<bool> comp(Q);
    vector<int> units;
    for(int i=1;i<K;i++)if(gcd(i,K)==1)units.push_back(i);
    vector<vector<int>> cols(K);
    for(int x:units){
        for(int j=0;j<int(units.size());j++)if(gcd(2*x*units[j]+1,K)==1)cols[x].push_back(j);
    }
    vector<U> y(units.size());vector<int> ps;
    for(int p=3;p<Q;p+=2)if(!comp[p]){
        if(p<=Q/p)for(int k=p*p;k<Q;k+=2*p)comp[k]=true;
        if(p>97)ps.push_back(p);
    }
    cout<<H<<' '<<R<<' '<<ps.size()<<' '<<units.size()<<' '<<scale<<'\n';
    reverse(ps.begin(),ps.end());
    U total=0;
    for(int q:ps){
        U den=U(q)*q,v=scale/den;
        total+=v+1;
        for(int i:cols[q%K])y[i]+=v;
        auto it=min_element(y.begin(),y.end());
        assert(*it<=total&&total<scale);
        // Streaming, only retain integer endpoints needed to check rate steps.
        cout<<q<<' '<<total<<' '<<*it<<' '<<units[it-y.begin()]<<'\n';
    }
    cerr<<ps.size()<<' '<<y.size()<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<'\n';
}
