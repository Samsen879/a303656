// Here: bash code/widesweep.sh 1024 2 0 1 21
#define APPEND_WINDOW
#define BRIDGE_PRICE
#define BRIDGE_FRAMES
#define BRIDGE_LOW 11
#define BRIDGE_FUSED
#define SWEEP
#define SWEEP_ALL
#define WIDE_SWEEP
#define main original_windows_main
#include "windows.cpp"
#undef main

int main(int argc,char**argv){
    insist(argc==6);
    int n=stoi(argv[1]),s=stoi(argv[2]),v=stoi(argv[3]),d=stoi(argv[4]);
    slotbits=stoi(argv[5]);
    insist(n==256||n==512||n==1024||n==1536||n==2048);
    insist(s>=0&&s<BRIDGE_LOW&&0<=v&&v<d&&d<=256&&slotbits>=17&&slotbits<=25);
    rlimit limit{6410ull<<20,6410ull<<20};
    insist(!setrlimit(RLIMIT_AS,&limit));
    const auto start=now();
    cut=16;origin=n==256?38:39;split=3;
    lower=10000000;upper=U(n)<<31;
    build();
    packed::Blocks b(n,".work/lo");
    insist(upper==b.limit);
    Sweep w;
    vector<Label> a;
    U terms=0,labels=0,maxm=0,maxnodes=0,peak=0;
    auto finish=[&](){
        if(a.empty())return;
#ifdef WIDE_SMALL
        vector<Label> sample;
        for(int j=0;j<=1;j++){
            auto c=count_if(a.begin(),a.end(),[&](auto p){return binof(p.p)==j;});
            int i=0;
            for(auto &p:a)if(binof(p.p)==j){
                if(i<6||i>=c-6){
                    sample.push_back(p);
                    cout<<"point,"<<p.p<<','<<p.q<<','<<p.h<<','<<p.g<<'\n';
                }
                i++;
            }
        }
        a=sample;
#endif
        peak=max<U>(peak,a.size());
        w.round(a.data(),a.data()+a.size());
        maxm=max<U>(maxm,w.used);maxnodes=max<U>(maxnodes,w.nodes.size());
        add(terms,U(a.size())*a.size());add(labels,U(a.size()));
        rusage ru{};insist(!getrusage(RUSAGE_SELF,&ru));
        cerr<<"q "<<a[0].q<<" count "<<a.size()<<" slots "<<w.used<<" nodes "<<w.nodes.size()
            <<" cpu "<<clock()/1e6<<" KiB "<<ru.ru_maxrss<<endl;
        a.clear();
    };
    U total=b.range(s,s+1,[&](int j,const packed::Entry& z){
        auto [q,p,x,y]=z;
        insist(s==j&&q<3001&&x&&y&&p>lower&&p<=upper&&p/2%x==0&&p/2%y==0);
        if(q/2%U(d)!=U(v))return;
        if(!a.empty()&&a.back().q!=q)finish();
        insist(a.size()<12000000);
        a.push_back({p,q,p/2/x,p/2/y});
    });
    finish();
#ifdef WIDE_SMALL
    insist(labels<=total);
#else
    insist(labels<=total&&(d>1||labels==total));
#endif
    auto &out=w.tab;
    U check=0;
    for(auto t:out.terms)add(check,t);
    insist(check==terms);
    out.print();
    rusage ru{};insist(!getrusage(RUSAGE_SELF,&ru));
    cerr<<"full "<<total<<" labels "<<labels<<" ordered "<<terms<<" peak "<<peak
        <<" slots "<<maxm<<" nodes "<<maxnodes<<" products "<<w.product_count
        <<" wall "<<now()-start<<" cpu "<<clock()/1e6<<" KiB "<<ru.ru_maxrss<<endl;
}
