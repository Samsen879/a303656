// Here: bash code/sweep_bench.sh 128 3 8 12
#define BRIDGE_PRICE
#define BRIDGE_FRAMES
#define APPEND_WINDOW
#define SWEEP
#define main add_main
#include "windows.cpp"
#undef main
int main(int argc,char**argv){
    insist(argc>=3);
    rlimit lim{3000ull<<20,3000ull<<20};insist(!setrlimit(RLIMIT_AS,&lim));
    int n=stoi(argv[1]);slotbits=22;cut=16;origin=30+__builtin_ctz(unsigned(n));split=3;
    lower=10000000;upper=U(n)<<31;build();
    for(int i=2;i<argc;i++){
        packed::Blocks data(n);int s=stoi(argv[i]);
        vector<Label> rows;
        struct Stop{};
        try{
            data.range(s,s+1,[&](int,const packed::Entry& e){
                auto [q,p,a,b]=e;
                if(!rows.empty()&&q!=rows.front().q)throw Stop{};
                rows.push_back({p,q,p/2/a,p/2/b});
            });
        }catch(Stop&){}
        insist(!rows.empty());
        Sweep w;
        double t=now();auto c=clock();
        w.round(rows.data(),rows.data()+rows.size());
        rusage r{};getrusage(RUSAGE_SELF,&r);
        cerr<<"q "<<rows.front().q<<" CPU "<<double(clock()-c)/CLOCKS_PER_SEC<<" wall "<<now()-t
            <<" peak KiB "<<r.ru_maxrss<<" keys "<<w.keys.size()<<" nodes "<<w.nodes.size()
            <<" terms "<<w.tab.visits<<" pair blocks "<<w.product_count<<"\n";
        w.tab.print();
    }
}
