// Here: bash code/directrow.sh 256 1024 0 4 0
#define BRIDGE_SHARED_ONLY
#define BRIDGE_FUSED
#define BRIDGE_FRAMES
#define BRIDGE_LOW 11
#include "cost39.cpp"
int main(int argc,char**argv){
    chk(argc==6);
    int i=stoi(argv[1]),j=stoi(argv[2]),s0=stoi(argv[3]),s1=stoi(argv[4]),mode=stoi(argv[5]);
    chk(256<=i&&i<j&&j<=2048&&0<=s0&&s0<s1&&s1<=11&&(mode==0||mode==1||mode==31||mode==127));
    rlimit limit{2300ull<<20,2300ull<<20};chk(setrlimit(RLIMIT_AS,&limit)==0);
    Blocks blocks(j,".work/lo",i);init();
    Work w(23);vector<Entry> a;
    cout<<"slice,groups,old,new,cross,inner,peak,unique,visits,special,Li,Lc,Ui,Uc,Gi,Gc,G0\n";
    for(int s=s0;s<s1;s++){
        w.stat=Stats{};
        auto finish=[&](){
            if(a.empty())return;
            w.round(a.data(),a.data()+a.size(),0);
            a.clear();
        };
        U total=0;
        U m=blocks.range(s,s+1,[&](int z,const Entry&e){
            chk(z==s&&e.p>border(i)&&e.p<=blocks.limit&&e.a&&e.b&&e.p/2%e.a==0&&e.p/2%e.b==0);
            if(gcd(e.a,e.b)<=U(mode))return;
            ++total;
            if(!a.empty()&&a.back().q!=e.q)finish();
            chk(a.size()<5000000);
            a.push_back(e);
        });
        finish();
        chk(total==w.stat.fresh&&total<=m&&!w.stat.old&&(mode||m==total));
        w.stat.print(s);
        rusage ru{};chk(getrusage(RUSAGE_SELF,&ru)==0);
        cerr<<"slice "<<s<<" labels "<<total<<" cpu "<<clock()/1e6<<" KiB "<<ru.ru_maxrss<<endl;
    }
}
