// From here: bash code/low.sh 256 272 0 4
// Merge the stored full top slices within a complete dyadic interval.
#define BRIDGE_DIRECTION_ONLY
#include "orient.cpp"
int main(int argc,char** argv){
#ifdef BRIDGE_SHARD
    chk(argc==7);
    const int part=stoi(argv[5]),parts=stoi(argv[6]);
    chk(2<=parts&&parts<=256&&0<=part&&part<parts);
#else
    chk(argc==5);
#endif
    int lo=stoi(argv[1]),end=stoi(argv[2]),s0=stoi(argv[3]),s1=stoi(argv[4]);
#ifdef BRIDGE_FUSED
    chk(lo==0&&end>=256&&end<=(1<<(maxbits-31))&&(end<=1024||s1<=2)&&0<=s0&&s0<s1&&s1<=BRIDGE_LOW);
#else
    chk(256<=lo&&lo<end&&end<=(1<<(maxbits-31))&&end-lo<=512&&0<=s0&&s0<s1&&s1<=BRIDGE_LOW);
#endif
    // A caller can impose a lower limit. Never raise either inherited bound.
    rlimit mem{};
    chk(!getrlimit(RLIMIT_AS,&mem));
    mem.rlim_max=min<rlim_t>(mem.rlim_max,6480ull<<20);
    mem.rlim_cur=min(mem.rlim_cur,mem.rlim_max);
    chk(!setrlimit(RLIMIT_AS,&mem));
    const auto start=chrono::steady_clock::now();
    Blocks blocks(end,".work/lo",lo);
    init();
    #ifdef BRIDGE_WIDE_SLOT
    Work base(24);
#else
    Work base(23);
#endif
    // The first two slices never enter Worker::group. The five-slice
    // prefix needs much less virtual address space than the general job.
    orient::Worker w(997,s1<=2?0u:(BRIDGE_LOW==5?28000000u:orient::Worker::item_limit));
    vector<Entry> rows;
#ifdef BRIDGE_FUSED
    cout<<"fused,";
#else
    cout<<"low,";
#endif
    cout<<lo<<','<<end<<','<<s0<<','<<s1;
#ifdef BRIDGE_SHARD
    chk(s1==s0+1);
    cout<<','<<part<<','<<parts;
#endif
    cout<<endl;
    for(int s=s0;s<s1;s++){
        base.stat=Stats{};w.stat=orient::Totals{};
        auto finish=[&](){
            if(rows.empty())return;
            base.round(rows.data(),rows.data()+rows.size(),0);
            if(s>=2)w.group(rows);
            rows.clear();
        };
#ifdef BRIDGE_SHARD
        U kept=0;
#endif
        auto take=[&](int j,const Entry&e){
            chk(s==j&&e.a&&e.b&&e.p/2%e.a==0&&e.p/2%e.b==0);
#ifdef BRIDGE_SHARD
            if((e.q/2)%U(parts)!=U(part))return;
            ++kept;
#endif
            if(!rows.empty()&&rows.back().q!=e.q)finish();
            chk(rows.size()<4000000);
            rows.push_back(e);
        };
        U size=blocks.range(s,s+1,take);finish();
#ifdef BRIDGE_SHARD
        cout<<"full,"<<size<<endl;
        size=kept;
#endif
        const auto& a=base.stat;
        chk(a.fresh==size&&!a.old&&a.groups<=size);
        cout<<"gram,";base.stat.print(s);
        if(s>=2){
            auto& b=w.stat;
            chk(a.fresh==b.labels&&a.groups==b.groups&&a.peak==b.peak&&a.visits==b.divs
                &&a.inner==b.ordered&&a.sum[2][0].str()==b.G.str());
            cout<<"orient,";b.print(s);
        }
        rusage ru{};getrusage(RUSAGE_SELF,&ru);
        cerr<<"slice "<<s<<" labels "<<size<<" unique "<<a.unique<<" items "<<w.stat.maxitems
            <<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
            <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" peak KiB "<<ru.ru_maxrss<<endl;
    }
}
