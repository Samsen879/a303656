// From here: bash code/memory.sh 256 257 20 997
// Generate fresh blocks in memory, check their complete decode, then price
// every label by (234); on slices [2,stop) also apply (316).
#include <array>
#include <cstdio>
#include <cstring>
#include <memory>
#include <string>
namespace packed { FILE *buffer_file(const std::string&,const char*); }
#define BRIDGE_MEMORY
#define BRIDGE_GENERATOR_ONLY
#include "extend.cpp"
#define BRIDGE_DIRECTION_ONLY
#include "orient.cpp"
#ifdef COLLECT_CRITICAL
#include "critical.hpp"
#endif
namespace packed {
struct PackedBuffer{
    static constexpr size_t cap=104857600;
    unique_ptr<char[]> data;
    bool opened=false;
};
static array<PackedBuffer,1u<<(maxbits-31)> buf;
FILE *buffer_file(const string& name,const char *mode){
    unsigned i=stoul(name);
    chk(i<buf.size()&&path("",i)==name);
    auto& v=buf[i];
    if(!strcmp(mode,"wb")){
        chk(!v.opened);
        v.opened=true;v.data.reset(new char[PackedBuffer::cap]);
        return fmemopen(v.data.get(),PackedBuffer::cap,"w+b");
    }
    chk(!strcmp(mode,"rb")&&v.opened);
    Header h;memcpy(&h,v.data.get(),sizeof h);
    chk(h.pos[count]>0&&h.pos[count]<PackedBuffer::cap);
    return fmemopen(v.data.get(),h.pos[count],"rb");
}
}
#ifdef BRIDGE_FOLD
// Save exactly the first 'cut' slices. The header still records the original
// counts and offsets, so a regular full Reader refuses these shorter files.
static void short_file(int i,U n){
    string file=path(".work/lo",i);
    const char *src=buf[i].data.get();
    FILE *old=fopen(file.c_str(),"rb");
    if(old){
        vector<char> compare(n);
        chk(fread(compare.data(),1,n,old)==n&&getc(old)==EOF&&feof(old));
        chk(!memcmp(compare.data(),src,n)&&!fclose(old));
    }else{
        FILE *out=fopen(file.c_str(),"wbx");chk(out);
        chk(fwrite(src,1,n,out)==n&&!fclose(out));
        old=fopen(file.c_str(),"rb");chk(old);
        vector<char> compare(n);
        chk(fread(compare.data(),1,n,old)==n&&getc(old)==EOF&&feof(old));
        chk(!memcmp(compare.data(),src,n)&&!fclose(old));
    }
}
#endif
int main(int argc,char** argv){
#ifdef BRIDGE_SPACING
    chk(argc==6);
    ofstream edges(argv[5]);
    chk(edges.good());
#else
    chk(argc==5);
#endif
    int lo=stoi(argv[1]),hi=stoi(argv[2]),stop=stoi(argv[3]),cap=stoi(argv[4]);
    chk(0<=lo&&lo<hi&&hi<=int(buf.size())&&hi-lo<=32&&2<=stop&&stop<=35&&0<cap&&cap<=4096);
    rlimit limit{6220ull<<20,6220ull<<20};chk(!setrlimit(RLIMIT_AS,&limit));
    const auto start=chrono::steady_clock::now();
    auto report=[&](){
        rusage ru{};getrusage(RUSAGE_SELF,&ru);
        cerr<<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
            <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" peak KiB "<<ru.ru_maxrss<<endl;
    };
    U labels=0;
#ifdef COLLECT_CRITICAL
    chk(lo>=4096&&hi<=8192);
    critical::Census census;
#endif
#ifdef BRIDGE_FOLD
    chk(stop==BRIDGE_FOLD&&cap==1);
    U kept[packed::count]{};
#endif
    cout<<"range,"<<lo<<','<<hi<<','<<stop<<','<<cap<<endl;
    for(int i=lo;i<hi;i++){
        U a=border(i),b=border(i+1);
#ifdef SHORT_INTERVAL_TEST
        const U width=i<=256?65536:8192;
        auto rows=generate_rows(a,a+width);
        auto last=generate_rows(b-width,b);
        rows.insert(rows.end(),last.begin(),last.end());
        for(const auto& d:rows)cout<<"sample,"<<d.p<<','<<d.q<<','<<d.p/2/d.a<<','<<d.p/2/d.b<<'\n';
#else
        auto rows=generate_rows(a,b);
#endif
#ifdef COLLECT_CRITICAL
        for(auto& e:rows)census.add(e,43);
#endif
        sort(rows.begin(),rows.end());
        const string filename=path("",i);
        Writer out(filename,a,b,rows);
        Reader in(filename);
        chk(in.head.lo==a&&in.head.hi==b&&in.head.rows[packed::count]==rows.size());
        size_t ptr=0;
        for(int s=0;s<packed::count;s++){
            in.start(s);
            while(in.left){
                auto e=rows.at(ptr++),d=in.next();
                chk(e.p==d.p&&e.q==d.q&&e.a==d.a&&e.b==d.b);
            }
        }
        chk(ptr==rows.size());labels+=ptr;
        cout<<"block,"<<i<<','<<a<<','<<b<<','<<ptr<<endl;
#ifdef BRIDGE_FOLD
        short_file(i,in.head.pos[stop]);
        cout<<"saved,"<<i<<','<<in.head.rows[stop]<<','<<in.head.pos[stop]<<endl;
        for(int s=0;s<stop;s++)kept[s]+=in.head.rows[s+1]-in.head.rows[s];
#endif
        cerr<<"block "<<i<<" labels "<<ptr<<" bytes "<<out.head.pos[packed::count];report();
    }
#ifdef COLLECT_CRITICAL
#ifdef SHORT_INTERVAL_TEST
    constexpr bool sample=true;
#else
    constexpr bool sample=false;
#endif
    census.save(string(argv[5])+".bin",lo,hi,43,labels,sample);
    census=critical::Census{};
#endif
    Blocks blocks(hi,"",lo);
    init();
    Work core(22);orient::Worker angle(cap);
    vector<Entry> rows;
    U seen=0;
    for(int s=0;s<packed::count;s++){
#ifdef BRIDGE_FOLD
        if(s<stop){cout<<"kept,"<<s<<','<<kept[s]<<endl;seen+=kept[s];continue;}
#endif
        core.stat=Stats{};angle.stat=orient::Totals{};
        bool use=s>=2&&s<stop;
        auto finish=[&](){
            if(rows.empty())return;
            core.round(rows.data(),rows.data()+rows.size(),0);
            if(use)angle.group(rows);
            rows.clear();
        };
        auto take=[&](int j,const Entry&e){
            chk(j==s&&e.a&&e.b&&e.p/2%e.a==0&&e.p/2%e.b==0);
            if(!rows.empty()&&e.q!=rows.back().q)finish();
            chk(rows.size()<2000000);
            rows.push_back(e);
        };
        U size=blocks.range(s,s+1,take);finish();
        auto& a=core.stat;
        chk(!a.old&&size==a.fresh);seen+=size;
        cout<<"gram,";a.print(s);
#ifdef BRIDGE_SPACING
        a.spacing.emit(edges,s,a.sum[2][0]);
#endif
        if(use){
            auto& b=angle.stat;
            chk(b.labels==a.fresh&&b.groups==a.groups&&b.divs==a.visits&&b.peak==a.peak
                &&b.ordered==a.inner&&b.G.str()==a.sum[2][0].str());
            cout<<"orient,";b.print(s);
        }
        cerr<<"slice "<<s<<" labels "<<size<<" unique "<<a.unique<<" items "<<angle.stat.maxitems;
        report();
    }
#ifdef BRIDGE_SPACING
    edges.close();chk(edges.good());
#endif
    chk(labels==seen);
    cout<<"done,"<<seen<<endl;
}
