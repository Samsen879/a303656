// Here: bash code/qbench.sh 1024 1056 3001 3200
#include "qdirect.hpp"
using namespace direct;
int main(int argc,char**argv){
    must(argc==5||argc==6);
    auto beg=chrono::steady_clock::now();
    build();
    int a=stoi(argv[1]),b=stoi(argv[2]);
    Search S(a,b,stoi(argv[3]),stoi(argv[4]));
    U count[6]={};
    auto emit=[&](U p,I q,U c,U d,int n,const Factor* v){
        T t=1;
        for(int i=0;i<n;i++)t*=v[i].power;
        must(t==d&&c*d==p/2);
        count[c==1?0:c==3?1:c<16?2:c<64?3:c<512?4:5]++;
        if(argc==6)cout<<p<<" "<<q<<" "<<c<<" "<<d<<"\n";
    };
    S.run(emit);S.stats();
    cout<<"C";for(auto x:count)cout<<' '<<x;cout<<"\n";resources(beg);
}
