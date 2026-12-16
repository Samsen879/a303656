// Here: mkdir -p .work && TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/raydata.cpp -o .work/raydata && timeout 1600 .work/raydata 10000000 2000000000 .work/rays2b.bin
// Additional window: timeout 1600 .work/raydata 2000000000 4000000000 .work/upper4.bin
#define ORDERS_LIBRARY
#include "exterior.cpp"
#include <fstream>
struct Record{u32 p,q,h,g;};
static_assert(sizeof(Record)==16);
#ifndef RAYDATA_LIBRARY
vector<Record> rows;
struct Factorization{
    u32 f[11]{},k=0;
    void insert(u32 l){check(k<10&&(!k||f[k-1]<l));f[k++]=l;}
    void calc(u32 p){
        u32 h=(p-1)/2,g=h,t=h,q=0;
        for(u32 i=0;i<k;i++){
            u32 l=f[i];
            check(t%l==0);
            do{t/=l;}while(t%l==0);
        }
        if(t>1)insert(t);
        for(u32 i=0;i<k;i++){
            u32 l=f[i];
            while(h%l==0&&power(9,h/l,p)==1)h/=l;
            while(g%l==0&&power(25,g/l,p)==1)g/=l;
            if(h%l==0||g%l==0)q=l;
        }
        check(q>=3&&power(9,h,p)==1&&power(25,g,p)==1);
        check((p-1)%(2*(h/gcd(h,g)*g))==0);
        check(rows.size()<rows.capacity());
        rows.push_back({p,q,h,g});
    }
};
int main(int argc,char**argv){
    if(argc!=4)throw invalid_argument("lo hi bin");
    u32 Y=stoul(argv[1]),hi=stoul(argv[2]);
    check(Y%4==0&&Y>=4&&Y<hi&&hi%4==0&&hi<=4000000000u&&Y>hi/Y);
    rlimit lim{912ull<<20,912ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    auto start=chrono::steady_clock::now();
    auto sec=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    vector<u32> ps;
    for(u32 i=3;i<=hi/i;i+=2){
        bool good=true;
        for(u32 l:ps){if(l>i/l)break;if(i%l==0){good=false;break;}}
        if(good)ps.push_back(i);
    }
    rows.reserve(min(53000000u,(hi-Y)/4+1));
    for(u32 u=Y/4;u<hi/4;){
        u32 v=min(u+(1u<<17),hi/4);
        vector<uint8_t> comp(v-u);
        vector<Factorization> a(v-u);
        for(u32 l:ps){
            if(l*l>=4*v)break;
            u32 d=l%4==1?(3*l-3)/4:(l-3)/4;
            for(u32 t=u+(d+l-u%l)%l;t<v;t+=l)comp[t-u]=1;
            for(u32 t=u+((l-1)/2+l-u%l)%l;t<v;t+=l)if(!comp[t-u])a[t-u].insert(l);
        }
        for(u32 t=u;t<v;t++)if(!comp[t-u])a[t-u].calc(4*t+3);
        u=v;
        if((u-Y/4)%(1u<<26)==0)cerr<<u*4<<" "<<sec()<<"\n";
    }
    sort(rows.begin(),rows.end(),[](Record a,Record b){return a.q==b.q?a.p<b.p:a.q<b.q;});
    ofstream out(argv[3],ios::binary);check(bool(out));
    out.write(reinterpret_cast<const char*>(rows.data()),rows.size()*sizeof(Record));out.close();check(bool(out));
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"rows "<<rows.size()<<" wall "<<sec()<<" peak KiB "<<ru.ru_maxrss<<"\n";
}
#endif
