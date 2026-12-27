// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/selected.cpp -o .work/selected && .work/selected 10000000 400000000 59 109
#define COMPRESS_LIBRARY
#include "compress.cpp"
#include <map>
int main(int argc,char**argv){
    if(argc<4)throw invalid_argument("lo hi [q...]");
    u32 lo=stoul(argv[1]),hi=stoul(argv[2]);
    check(hi<=400000000&&lo>=3&&lo<hi);
    rlimit lim{256UL<<20,256UL<<20};
    check(!setrlimit(RLIMIT_AS,&lim));
    sieve(lo,hi);
    cout<<lo<<" "<<hi<<" "<<panel.size()<<"\n";
    for(int k=3;k<argc;k++){
        const u32 q=stoul(argv[k]);
        check(q>=3);
        auto ends=equal_range(panel.begin(),panel.end(),Order{q,1,1});
        map<pair<u32,u32>,u32> counts;
        for(auto it=ends.first;it!=ends.second;it++)
            counts[{it->h,it->g}]++;
        for(const auto &x:counts)cout<<q<<" "<<x.first.first<<" "<<x.first.second<<" "<<x.second<<"\n";
    }
}
