// Replay here: bash code/windows.sh
// T, ordered and normalized in Python. No square roots or binary floating point in prices.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <tuple>
#include <vector>
#include <omp.h>
#ifdef BRIDGE_PRICE
#include "stream.hpp"
#endif
using namespace std;
using I=uint32_t; using U=uint64_t; using T=__uint128_t;
static inline void insist(bool ok) { if(!ok) throw logic_error("pricing invariant"); }
static inline void add(U& x,U y) { insist(!__builtin_add_overflow(x,y,&x)); }
static inline void add(T& x,T y) { insist(!__builtin_add_overflow(x,y,&x)); }
static string dec(T x) {
    string s;
    do {s.push_back(char(48+x%10)); x/=10;} while(x);
    reverse(s.begin(),s.end());return s;
}
#ifdef APPEND_WINDOW
constexpr int W=58,N=2,K=6;
#ifdef WIDE_SWEEP
constexpr U MAXR=(1ull<<41)/5, MAXH=1ull<<41;
#else
constexpr U MAXR=54975581388ull, MAXH=1ull<<38;
#endif
#else
constexpr int W=58, N=16, K=6;
constexpr U MAXR=27487790694ull, MAXH=1ull<<37;
#endif
constexpr U ONE=U(1)<<W;
constexpr I SMALL=32768;
int origin,cut,split;
#ifdef BRIDGE_PRICE
using DivKey=U;
int slotbits;
#else
using DivKey=I;
constexpr int slotbits=20;
#endif
U lower,upper;
struct Raw {I p,q,h,g;};
static_assert(sizeof(Raw)==16);
struct Label {U p,q,h,g;};
int band(U q) {return (q>3)+(q>31)+(q>97)+(q>997)+(q>9973);}
int binof(U p) {
#ifdef APPEND_WINDOW
    return p>(1ull<<origin);
#else
    int j=63-__builtin_clzll(p);
    int b=j-origin+(split&&p>4000000000ULL);
#ifdef BRIDGE_PRICE
    if(split==2&&(p==5415470351ULL||p==8705089891ULL))b=8;
#endif
    insist(0<=b&&b<N);return b;
#endif
}
U strip(U x,U q){while(x%q==0)x/=q;return x;}
struct Fee {
    T lo=0,hi=0;
    U n=0;
    void merge(const Fee& f) {add(lo,f.lo);add(hi,f.hi);add(n,f.n);}
};
// the diagonal is also recorded separately in diag
struct Table {
    Fee cell[K][N][N][4],diag[K][N];
    U labels[K][N]{},group[K]{},terms[K]{},heavy=0,direct=0,visits=0;
    void merge(const Table& a){
        for(int k=0;k<K;k++){
            add(group[k],a.group[k]);add(terms[k],a.terms[k]);
            for(int i=0;i<N;i++){
                add(labels[k][i],a.labels[k][i]);diag[k][i].merge(a.diag[k][i]);
                for(int j=i;j<N;j++)for(int c=0;c<4;c++)
                    cell[k][i][j][c].merge(a.cell[k][i][j][c]);
            }
        }
        add(heavy,a.heavy);add(direct,a.direct);add(visits,a.visits);
    }
    void print(){
        cout<<"grid,"<<W<<","<<lower<<","<<upper<<","<<origin<<","<<split<<"\n";
        U n=0,t=0;
        for(int k=0;k<K;k++){
            U s=0;
            cout<<"band,"<<k<<","<<group[k]<<","<<terms[k]<<"\n";
            for(int i=0;i<N;i++){
                auto &d=diag[k][i];insist(d.n==labels[k][i]);n+=d.n;
                if(d.n)cout<<"diag,"<<k<<","<<i<<","<<d.n<<","<<dec(d.lo)<<","<<dec(d.hi)<<"\n";
                for(int j=i;j<N;j++)for(int c=0;c<4;c++){
                    auto &f=cell[k][i][j][c];s+=f.n;
                    if(f.n)cout<<"cell,"<<k<<","<<i<<","<<j<<","<<c<<","<<f.n<<","<<dec(f.lo)<<","<<dec(f.hi)<<"\n";
                }
            }
            insist(s==terms[k]);t+=s;
        }
        cerr<<"labels "<<n<<" ordered "<<t<<" heavy "<<heavy<<" divisor queries "<<visits<<" direct "<<direct<<"\n";
    }
};
vector<uint16_t> spf;
vector<I> primes;
void build(){
    #ifdef BRIDGE_PRICE
    constexpr U maxp=262144;
#else
    constexpr U maxp=65535;
#endif
    U cap=min<U>(upper/10+1,30000001)|1;
    spf.resize(cap/2+1);
    for(U i=3;i<=maxp;i+=2){
        bool good=true;
        for(I l:primes){if(U(l)*l>i)break;if(i%l==0){good=false;break;}}
        if(!good)continue;
        primes.push_back(I(i));
        for(U j=i*i;j<=cap;j+=2*i)if(!spf[j/2])spf[j/2]=uint16_t(i);
    }
}
struct Inf {
    I z=0,v=1;
    void use(I l){if(l<=31){z+=2;v*=3;}else z++;}
};
template<class Fn> void factor(U x,Fn fn){
    insist(x>0&&x%2&&x<=MAXR);
    if(x/2>=spf.size()){
        for(U p:primes){
            if(p*p>x||x/2<spf.size())break;
            if(x%p)continue;
            int e=0; do{x/=p;e++;}while(x%p==0);
            fn(I(p),e);
        }
    }
    while(x>1){
        I p=x/2<spf.size()?spf[x/2]:0;
        if(!p){insist(x<=UINT32_MAX);fn(I(x),1);return;}
        int e=0; do{x/=p;e++;}while(x%p==0);
        fn(p,e);
    }
}
Inf inflation(U x){Inf f;factor(x,[&](I p,int){f.use(p);});return f;}
struct Div {DivKey d;Inf f;};
struct Divisors {
    Div a[2048];I first[11],last[11],n,k;
    void of(U r){
        n=1;k=0;a[0]={1,{}};
        factor(r,[&](I p,int e){
            insist(k<11);I m=n;DivKey pow=1;first[k]=m;
            for(int z=1;z<=e;z++){
                pow*=p;insist(n+m<=2048);
                for(I i=0;i<m;i++){auto f=a[i].f;f.use(p);a[n++]={a[i].d*pow,f};}
            }
            last[k++]=n;
        });
    }
};
struct Row{
    // ratio a:b = h:g, x=gcd(m,n), r=lcm(m,n)
    U a,b,H,m,n,x,r,w;
    int j;
    Inf f;
    explicit Row(const Label &z) {
        auto [p,q,h,g]=z;
        insist(p%4==3&&p>3&&q>2&&h&&g&&(p/2)%h==0&&(p/2)%g==0&&(h%q==0||g%q==0));
        j=binof(p);U t=gcd(h,g);
        a=h/t;b=g/t;H=max(h,g);m=strip(h,q);n=strip(g,q);x=gcd(m,n);
        r=(m/x)*n;f=inflation(r);
        insist(f.z<=20&&H<MAXH);
        T value=(T(ONE)<<f.z)/(H*f.v);
        insist(value>0&&value<UINT64_MAX);w=U(value);
    }
};
struct Rate{
    U a,b,den;int cat;
    Rate(const Row &x,const Row &y){
        bool e=x.a==x.b,f=y.a==y.b;
        cat=e&&f?0:e||f?1:x.a==y.a&&x.b==y.b?2:3;
        // min(u * min(H/h,H'/h'), v * min(H/g,H'/g'))
        if((x.a>x.b)!=(y.a>y.b)||e||f){a=b=den=1;return;}
        U s=max(x.a,x.b),t=max(y.a,y.b),h=min(x.a,x.b),g=min(y.a,y.b);
        if(T(s)*g>T(t)*h){s=t;h=g;}
        den=h;a=x.a>x.b?h:s;b=x.a>x.b?s:h;
    }
};
inline U first_weight(const Row &x,const Rate &r,U u,U v,Inf common) {
    T top=min(T(u)*r.a,T(v)*r.b);
    T bot=T(r.den)*x.H;
    insist(top>0&&top<=bot);
    T t;
    if(top<=(~T(0)>>W)) t=(top<<W)/bot;
    else {
        insist(bot<T(MAXH)*MAXH);
        T z=top<<48;
        t=((z/bot)<<10)+(((z%bot)<<10)/bot);
    }
    insist(x.f.z>=common.z&&x.f.v%common.v==0);
    // floor S*min(...)/H, then floor inflation quotient. Upper is not necessarily +1.
    return U(t);
}
struct Interval{U lo,hi;};
inline Interval coeff(const Row &x,const Rate &r,U u,U v,Inf common) {
    U t=first_weight(x,r,u,v,common);
    I z=x.f.z-common.z,v0=x.f.v/common.v;
    T lo=(T(t)<<z)/v0,hi=((T(t+1)<<z)+v0-1)/v0;
    insist(hi<=UINT64_MAX);
    return {U(lo),U(hi)};
}
inline void record(Fee &f,Interval x,U w,U count,int rep) {
    insist(count&&w<=UINT64_MAX-count&&x.lo<=x.hi);
    T a=T(x.lo)*w,b=T(x.hi)*(w+count);
    insist(b<=(~T(0))/rep);add(f.lo,a*rep);add(f.hi,b*rep);add(f.n,count*rep);
}
struct Mass {
    U w[N]; I c[N],mask;
    void clear(){mask=0;}
    void put(int j,U v){
        I bit=1u<<j;
        if(mask&bit){add(w[j],v);c[j]++;}
        else{mask|=bit;w[j]=v;c[j]=1;}
    }
    void minus(const Mass& y){
        insist(!(y.mask&~mask));
        for(I z=y.mask;z;z&=z-1){
            int j=__builtin_ctz(z);
            insist(w[j]>=y.w[j]&&c[j]>=y.c[j]);
            w[j]-=y.w[j];c[j]-=y.c[j];
            if(!c[j]){insist(!w[j]);mask^=1u<<j;}
        }
    }
};
struct Slot{DivKey d=0;I id=0,idx=0;};
struct Group{I pos,n;};
struct Worker{
    Table tab;
    vector<Slot> slots;
    vector<Mass> mass;
    vector<Row> v,temp;
    vector<Group> groups;
    Divisors divs;
    Mass scratch[2048];
    I id=0,used=0,mask=0;
    Worker():slots(SMALL+(1u<<slotbits)),mask((1u<<slotbits)-1){
#ifdef BRIDGE_PRICE
        mass.reserve((mask+1)*3/4);
#endif
    }
    Slot& slot(DivKey d){
        if(d<SMALL)return slots[d];
#ifdef BRIDGE_PRICE
        I i=(d*0x9e3779b97f4a7c15ULL)>>(64-slotbits);
#else
        I i=(d*0x9e3779b9u)>>12;
#endif
        while(slots[SMALL+i].id==id&&slots[SMALL+i].d!=d)i=(i+1)&mask;
        return slots[SMALL+i];
    }
    void heavy(I start,I end,int k){
        insist(++id);used=0;tab.heavy++;
        auto &y=v[start];
        for(I i=start;i<end;i++){
            auto&r=v[i];divs.of(r.x);
            for(I j=0;j<divs.n;j++){
                DivKey d=divs.a[j].d;auto &s=slot(d);
                if(s.id!=id){
                    insist(used<(mask+1)*3/4);
                    s={d,id,used++};
                    if(used>mass.size())mass.emplace_back();
                    mass[s.idx].clear();
                }
                mass[s.idx].put(r.j,r.w);
            }
        }
        U c=y.m/y.x,e=y.n/y.x;
        for(I i=start;i<v.size();i++){
            auto &x=v[i];divs.of(x.r);tab.visits+=divs.n;
            for(I j=0;j<divs.n;j++){
                auto &s=slot(divs.a[j].d);
                if(s.id==id)scratch[j]=mass[s.idx];
                else scratch[j].clear();
            }
            for(I j=0;j<divs.k;j++){
                I step=divs.first[j],span=divs.last[j];
                for(I a=0;a<divs.n;a+=span)
                    for(I b=a;b<a+span-step;b++)if(scratch[b+step].mask)
                        scratch[b].minus(scratch[b+step]);
            }
            U total=0;int rep=i<end?1:2;
            Rate rate(x,y);
            U m=gcd(x.m,c),n=gcd(x.n,e),w=gcd(x.r,c*e);
            for(I j=0;j<divs.n;j++){
                auto &z=scratch[j];if(!z.mask)continue;
                U l=divs.a[j].d;
                auto f=w==1?divs.a[j].f:inflation(w*gcd(x.r/w,l));
                auto cw=coeff(x,rate,m*gcd(x.m/m,l),n*gcd(x.n/n,l),f);
                for(I t=z.mask;t;t&=t-1){
                    int h=__builtin_ctz(t),a=min(x.j,h),b=max(x.j,h);
                    total+=z.c[h];
                    record(tab.cell[k][a][b][rate.cat],cw,z.w[h],z.c[h],rep);
                }
            }
            insist(total==end-start);
        }
    }
    void prepare(const Label *a,const Label *b,int k){
        groups.clear();
        tab.group[k]++;tab.terms[k]+=U(b-a)*(b-a);
        v.clear();
        for(;a!=b;++a){
            v.emplace_back(*a);const Row &x=v.back();
            tab.labels[k][x.j]++;
            // top power of D is max(h/m,g/n)
            U L=max(a->h/x.m,a->g/x.n);
            U z=ONE/L;
            record(tab.diag[k][x.j],{z,z+1},x.w,1,1);
        }
        insist(v.size()<(1u<<31));
        if(v.size()>=I(cut)){
            sort(v.begin(),v.end(),[](const Row &x,const Row &y){return tie(x.a,x.b)<tie(y.a,y.b);});
            groups.clear();
            for(I i=0,j;i<v.size();i=j){
                for(j=i+1;j<v.size()&&v[i].a==v[j].a&&v[i].b==v[j].b;j++){}
                groups.push_back({i,j-i});
            }
            sort(groups.begin(),groups.end(),[](Group u,Group v){return u.n!=v.n?u.n>v.n:u.pos<v.pos;});
            temp.clear();temp.reserve(v.size());
            for(auto [pos,n]:groups)temp.insert(temp.end(),v.begin()+pos,v.begin()+pos+n);
            v.swap(temp);
        }
    }
    void round(const Label *a,const Label *b){
        int k=band(a->q);
        prepare(a,b,k);
        I first=0;
        {
            for(auto g:groups){
                if(g.n<I(cut))break;
                heavy(first,first+g.n,k);first+=g.n;
            }
        }
        for(I i=first;i<v.size();i++){
            auto &x=v[i];tab.direct+=i-first+1;
            for(I j=first;j<=i;j++){
                auto &y=v[j];Rate r(x,y);
                U d=gcd(x.r,y.r);
                U a=x.m==x.r&&y.m==y.r?d:gcd(x.m,y.m);
                U b=x.n==x.r&&y.n==y.r?d:gcd(x.n,y.n);
                auto z=coeff(x,r,a,b,inflation(d));
                record(tab.cell[k][min(x.j,y.j)][max(x.j,y.j)][r.cat],z,y.w,1,i==j?1:2);
            }
        }
    }
};
static double now() {return omp_get_wtime();}
#ifndef BRIDGE_PRICE
int main(int argc,char **argv){
    if(argc!=8)throw invalid_argument("sorted.bin lo hi origin cut split threads");
    lower=stoull(argv[2]);upper=stoull(argv[3]);origin=stoi(argv[4]);
    cut=stoi(argv[5]);split=stoi(argv[6]);int threads=stoi(argv[7]);
    insist(threads>=1&&threads<=4&&cut>0&&upper<=4000000000ULL&&lower<upper);
    rlimit lim{6500ull<<20,6500ull<<20};insist(!setrlimit(RLIMIT_AS,&lim));
    double start=now();build();
    ifstream in(argv[1],ios::binary);insist(bool(in));
    vector<Worker> wk(threads);
    vector<Label> rows;vector<size_t> ptr;
    U prev=0,q=0,num=0;
    auto flush=[&](){
        if(rows.empty())return;
        ptr.push_back(rows.size());
        long end=long(ptr.size())-1;
        #pragma omp parallel for schedule(dynamic,8) num_threads(threads)
        for(long i=0;i<end;i++)wk[omp_get_thread_num()].round(&rows[0]+ptr[i],&rows[0]+ptr[i+1]);
        num+=rows.size();ptr.clear();rows.clear();
        cerr<<num<<" "<<now()-start<<" s\n";
    };
    Raw t;
    while(in.read(reinterpret_cast<char*>(&t),sizeof t)){
        insist(t.q>q||(t.q==q&&t.p>prev));q=t.q;prev=t.p;
        if(t.p<=lower||t.p>upper)continue;
        if(rows.empty()||rows.back().q!=t.q){
            if(rows.size()>2500000)flush();
            ptr.push_back(rows.size());
        }
        rows.push_back({t.p,t.q,t.h,t.g});
    }
    insist(in.eof()&&in.gcount()==0);flush();
    Table out;
    for(auto& w:wk)out.merge(w.tab);
    out.print();
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"wall "<<now()-start<<" peak KiB "<<r.ru_maxrss<<"\n";
}
#else
#ifdef COMPACT
#include "compact.hpp"
#endif
#ifdef SWEEP
#include "sweep.hpp"
#endif
// Replay here: bash code/price.sh 32 0 3 3 22
int main(int argc,char**argv){
    if(argc!=6&&argc!=8&&argc!=9)throw invalid_argument("blocks first_slice last_excluded threads slotbits [upper cut [prefix]]");
    int blocks=stoi(argv[1]),s=stoi(argv[2]),last=stoi(argv[3]),threads=stoi(argv[4]);
    slotbits=stoi(argv[5]);cut=16;origin=23;split=2;
#ifdef APPEND_WINDOW
    split=3;origin=31+__builtin_ctz(unsigned(blocks))-1;
    insist(blocks>=2&&blocks<=256&&(blocks&(blocks-1))==0);
    insist(threads>=1&&threads<=4&&slotbits>=17&&slotbits<=23&&(argc==6||argc==9));
#else
    insist(blocks>=1&&blocks<=128&&threads>=1&&threads<=4&&slotbits>=17&&slotbits<=23);
#endif
    insist(slotbits<23||threads<=3);
    rlimit lim{6840ull<<20,6840ull<<20};insist(!setrlimit(RLIMIT_AS,&lim));
    double start=now();
    packed::Blocks data(blocks,argc==9?argv[8]:".work/p");
    lower=10000000;upper=data.limit;
    if(argc>=8){upper=stoull(argv[6]);cut=stoi(argv[7]);insist(upper>lower&&upper<=data.limit&&cut>=1);}
    build();
#ifdef SWEEP
    vector<Sweep> wk(threads);
#elif defined(COMPACT)
    vector<Compact> wk(threads);
#else
    vector<Worker> wk(threads);
#endif
    vector<Label> rows;vector<I> ptr;
    U num=0,peak=0,rounds=0;
    constexpr I threshold=3800000;
    rows.reserve(5500000);ptr.reserve(threshold+2);
    auto flush=[&](){
        if(rows.empty())return;
        rounds+=ptr.size();ptr.push_back(rows.size());
        long end=long(ptr.size())-1;
        int chunk=end>100000?256:end>512?16:1;
        #pragma omp parallel for schedule(dynamic,chunk) num_threads(threads)
        for(long i=0;i<end;i++)
            wk[omp_get_thread_num()].round(rows.data()+ptr[i],rows.data()+ptr[i+1]);
        num+=rows.size();
        cerr<<num<<" labels, last q "<<rows.back().q<<", "<<now()-start<<" s\n";
        ptr.clear();rows.clear();
    };
    U lastq=0,current=0;
    U count=data.range(s,last,[&](int,const packed::Entry& e){
        auto [q,p,a,b]=e;
        if(p>upper)return;
        if(q!=lastq){
            if(rows.size()>=threshold)flush();
            ptr.push_back(rows.size());current=0;lastq=q;
        }
        peak=max(peak,++current);
        insist(current<=1600000&&rows.size()<rows.capacity());
        insist((p/2)%a==0&&(p/2)%b==0);
        rows.push_back({p,q,p/2/a,p/2/b});
    });
    flush();insist(upper<data.limit||num==count);
    Table out;
    size_t maxused=0;
    for(auto& w:wk){out.merge(w.tab);
#if defined(COMPACT)||defined(SWEEP)
        maxused=max(maxused,w.nodes.size());
#else
        maxused=max(maxused,w.mass.size());
#endif
    }
    out.print();
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"blocks "<<blocks<<" slices ["<<s<<","<<last<<") rounds "<<rounds<<" peak "<<peak
        <<" largest table "<<maxused<<" wall "<<now()-start<<" peak KiB "<<r.ru_maxrss<<"\n";
    return 0;
}
#endif
