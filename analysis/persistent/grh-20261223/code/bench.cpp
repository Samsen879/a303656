// Here: bash code/bench.sh 128 3 1 16
#define BRIDGE_PRICE
#define BRIDGE_FRAMES
#define APPEND_WINDOW
#define COMPACT
#define main add_main
#include "windows.cpp"
#undef main
#include <sstream>
int main(int argc,char**argv){
    insist(argc==5);
    rlimit lim{3500ull<<20,3500ull<<20};insist(!setrlimit(RLIMIT_AS,&lim));
    int blocks=stoi(argv[1]),s=stoi(argv[2]),todo=stoi(argv[3]);
    slotbits=22;cut=stoi(argv[4]);origin=30+__builtin_ctz(unsigned(blocks));split=3;
    packed::Blocks data(blocks);
    lower=10000000;upper=data.limit;build();
    Worker a;
    Compact b;
    vector<Label> rows;
    auto emit=[&](){
        cerr<<"q "<<rows[0].q<<" labels "<<rows.size()<<'\n';
        auto compare=[&](auto& worker){
            clock_t u=clock();double z=now();
            worker.round(rows.data(),rows.data()+rows.size());
            cerr<<" CPU "<<double(clock()-u)/CLOCKS_PER_SEC<<" wall "<<now()-z<<"\n";
            ostringstream out;
            auto *sav=cout.rdbuf(out.rdbuf());
            worker.tab.print();cout.rdbuf(sav);
            return out.str();
        };
        string one=compare(a),two=compare(b);
        insist(one==two);
        cerr<<" size "<<b.used<<" nodes "<<b.nodes.size()<<" PASS\n";
        if(!--todo)exit(0);
        rows.clear();
    };
    data.range(s,s+1,[&](int,const packed::Entry& e){
        auto [q,p,u,v]=e;
        if(!rows.empty()&&rows[0].q!=q)emit();
        rows.push_back({p,q,p/2/u,p/2/v});
    });
    if(!rows.empty())emit();
}
