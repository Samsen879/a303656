// Here: bash code/cost39.sh 2 1 0 3 1 18
// Bilinear estimates for appending blocks [edge,n). All coefficients integral.
#include "stream.hpp"
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <climits>
#include <iostream>
#include <numeric>
#include <omp.h>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using I=uint32_t;
using B=__uint128_t;
using U=uint64_t;
constexpr B S=B(1)<<64;
constexpr U J=U(1)<<20;
constexpr I SMALL=1u<<16;
static inline void add(U& x,U v){chk(!__builtin_add_overflow(x,v,&x));}
static inline U fit(B v){chk(v<S);return U(v);}
struct Big {
    U x[4]{};
    inline void part(int i,B z){
        while(z){chk(i<4);z+=x[i];x[i++]=U(z);z>>=64;}
    }
    void term(U j,U a,U b){
        if(!a||!b)return;
        B z=B(a)*b;
        part(0,B(U(z))*j);
        part(1,(z>>64)*j);
    }
    void merge(const Big&other){for(int i=0;i<4;i++)part(i,other.x[i]);}
    string str()const{
        U y[4];for(int i=0;i<4;i++)y[i]=x[i];
        string a;
        do{
            B rem=0;for(int i=3;i>=0;i--){
                rem=(rem<<64)+y[i];y[i]=U(rem/10);rem%=10;
            }
            a.push_back(char('0'+rem));
        }while(y[0]|y[1]|y[2]|y[3]);
        reverse(a.begin(),a.end());return a;
    }
};
#ifdef MIXED_BILL
#include "modelmix.hpp"
#endif
#ifdef BRIDGE_SPACING
#include "spacing.hpp"
#endif
struct Stats {
#ifdef BRIDGE_SPACING
    Spacing spacing;
#endif
#ifdef MIXED_BILL
    Big mix[2][2]; // rates at 38/39; before and after the cut
#endif
    U groups=0,old=0,fresh=0,outer=0,inner=0,peak=0,unique=0,visits=0,large=0;
    Big G0;
    Big sum[3][2]; // raw lower, raw upper, projection upper; new inner and both mixed
    void merge(const Stats& a){
        G0.merge(a.G0);
#ifdef MIXED_BILL
        for(int i=0;i<2;i++)for(int k=0;k<2;k++)mix[i][k].merge(a.mix[i][k]);
#endif
        add(groups,a.groups);add(old,a.old);add(fresh,a.fresh);
        add(outer,a.outer);add(inner,a.inner);add(visits,a.visits);add(large,a.large);
        peak=max(peak,a.peak);unique=max(unique,a.unique);
        for(int i=0;i<3;i++)for(int k=0;k<2;k++)sum[i][k].merge(a.sum[i][k]);
    }
    void print(int s){
        cout<<s<<","<<groups<<","<<old<<","<<fresh<<","<<outer<<","<<inner<<","<<peak
            <<","<<unique<<","<<visits<<","<<large;
        for(auto& a:sum)for(auto& b:a)cout<<","<<b.str();
        cout<<","<<G0.str();
#ifdef MIXED_BILL
        for(auto& a:mix)for(auto& b:a)cout<<","<<b.str();
#endif
        cout<<endl;
    }
};
vector<uint16_t> spf;
vector<I> primes;
void init(){
    spf.resize(15000001);
    for(U i=3;i*i<=30000001;i+=2)if(!spf[i/2])
        for(U j=i*i;j<=30000001;j+=2*i)if(!spf[j/2])spf[j/2]=uint16_t(i);
    for(I i=3;i<=rootlimit;i+=2)if(!spf[i/2])primes.push_back(i);
}
inline U gamma16(U D,U k,U H){
    U t=D/H;
    if(D<=300001||t==1)return 16*t;
    if(B(16)*k*k<=D)return 16;
    B z=B(41*41*41)*k*k;
    U a=0,b=16*t;
    while(b-a>1){
        U m=(b+a)/2;
        if(B(m)*m*m>=(z+D-1)/D)b=m;else a=m;
    }
    return b;
}
struct Div{
    U d,j;
#ifdef BRIDGE_WEIGHT_BANDS
    I last=1,scale=0;
#endif
#ifdef MIXED_BILL
    U beta=MixedRates::F;
    I step=0;
#endif
};
struct Work {
    struct Slot{I id,pos;};
    struct Cell{
        U d,j,w[2][3];
#ifdef MIXED_BILL
        U price[2]{};
#endif
    };
#ifdef MIXED_BILL
    const MixedRates::Rates* grid=nullptr;
#endif
    I shift,mask,id=0;
    vector<Slot> slots;
    vector<Cell> cells;
    Stats stat;
    Div ds[divcap];
    int n=0;
    U num=0,den=1,nx=0,dx=1;
    explicit Work(int bits):shift(64-bits),mask((1u<<bits)-1),slots(SMALL+(1u<<bits)){
        cells.reserve(3u*((mask+1)/4));
    }
    void extend(U& r,U x,U p){
        U base=p<=31?4:2;
        num+=base==4?2:1;den*=base-1;
        if(x%p==0){nx+=base==4?2:1;dx*=base-1;}
        int k=n;U w=1,a=(base-1)*p-base;
#ifdef MIXED_BILL
        I step=0;
#endif
        do{
            w*=p;r/=p;chk(n+k<=int(divcap));
#ifdef MIXED_BILL
            U beta=0;
            if(grid){
                chk(p<MixedRates::Q);
                const auto&l=rates.local[p];chk(l.b);
                step+=l.b;
                beta=w==p?l.first:l.higher;
            }
#endif
            for(int i=0;i<k;i++){
                U j=ds[i].j/base;
                chk(j*base==ds[i].j);
                ds[n]={ds[i].d*w,j*a};
#ifdef BRIDGE_WEIGHT_BANDS
                chk(p<1001&&ds[i].last<p);ds[n].last=I(p);
                ds[n].scale=ds[i].scale+(p<=31?258:1);
#endif
#ifdef MIXED_BILL
                if(grid){
                    ds[n].beta=MixedRates::mul(ds[i].beta,beta);
                    ds[n].step=ds[i].step+step;
                }
#endif
                n++;
            }
            a=(base-1)*(p-1)*w;
        }while(r%p==0);
    }
    void divisors(U r,U x){
        n=1;ds[0]={1,J};num=nx=0;den=dx=1;
        if(r/2>=spf.size()){
            for(U p:primes){
                if(p*p>r||r/2<spf.size())break;
                if(r%p==0)extend(r,x,p);
            }
        }
        while(r>1){
            U p=r/2<spf.size()?spf[r/2]:0;
            if(!p)p=r;
            extend(r,x,p);
        }
        chk(num<=20&&nx<=num);stat.visits+=n;
    }
    inline Cell* locate(const Div& a){
        U d=a.d;
        I i=d<SMALL?I(d):SMALL+I((d*0x9e3779b97f4a7c15ULL)>>shift);
        while(slots[i].id==id){
            Cell* c=&cells[slots[i].pos];if(c->d==d)return c;
            chk(i>=SMALL);
            i=SMALL+((i+1-SMALL)&mask);
        }
        chk(cells.size()<(mask+1)*3/4);
        slots[i]={id,I(cells.size())};
        cells.push_back({a.d,a.j,{}});
#ifdef MIXED_BILL
        if(grid){
            chk(a.step<MixedRates::width);
            for(int k=0;k<2;k++)cells.back().price[k]=MixedRates::mul(grid->v[k][a.step],a.beta);
        }
#endif
        return &cells.back();
    }
    void one(const Entry&e,bool fresh){
        U M=e.p/2,C=gcd(e.a,e.b),D=M/C,H=M/min(e.a,e.b);
        U k=e.a/C*(e.b/C);chk(k&&D%k==0&&D%H==0&&D%e.q==0);
        U r=D,x=D/k;
        do{r/=e.q;}while(r%e.q==0);
        while(x%e.q==0)x/=e.q;
        chk(r%x==0&&r<(1ull<<(maxbits-1)));
        divisors(r,x);
        U t=gamma16(D,k,H);
        U lo=fit((S<<nx)/(dx*H)),hi=fit(((S<<num)+den*H-1)/(den*H));
        U cap=t==16*(D/H)?hi:fit(((S<<num)*t+16*den*D-1)/(16*den*D));
        chk(lo&&hi&&cap&&cap<=hi);
        if(fresh)stat.large+=t>16;
        for(int j=0;j<n;j++)if(auto*c=locate(ds[j])){
            U *w=c->w[fresh];
            if(x==r||x%c->d==0)add(w[0],lo);
            add(w[1],hi);add(w[2],cap);
        }
    }
    void round(const Entry*a,const Entry*b,U edge){
        const Entry*m=upper_bound(a,b,edge,[](U p,const Entry&e){return p<e.p;});
        U no=m-a,nn=b-m;
        stat.groups++;stat.old+=no;stat.fresh+=nn;
        stat.inner+=nn*nn;stat.outer+=2*nn*no;stat.peak=max(stat.peak,no+nn);
        chk(++id);cells.clear();
#ifdef MIXED_BILL
        grid=rates.at(a->q);
#endif
        for(auto p=m;p!=b;p++)one(*p,true);
        for(auto p=a;p!=m;p++)one(*p,false);
        stat.unique=max<U>(stat.unique,cells.size());
        for(const auto&c:cells){
            chk(c.j&&c.j<=J*c.d);
            stat.G0.term(c.j,c.w[0][2],c.w[0][2]);
#ifdef BRIDGE_SPACING
            chk(!no&&nn);
            stat.spacing.add(a->q,c.d,c.j,c.w[1][2]);
#endif
#ifdef MIXED_BILL
            if(grid)for(int k=0;k<2;k++)for(int s=0;s<2;s++)
                stat.mix[k][s].term(1,c.w[s][2],c.price[k]);
#endif
            for(int k=0;k<3;k++){
                U y=c.w[1][k];
                stat.sum[k][0].term(c.j,y,y);
                stat.sum[k][1].term(2*c.j,y,c.w[0][k]);
            }
        }
    }
};
#ifndef BRIDGE_SHARED_ONLY
int main(int argc,char**argv){
    chk(argc==7||argc==8);
    int n=stoi(argv[1]),e=stoi(argv[2]),first=stoi(argv[3]),end=stoi(argv[4]);
    int nt=stoi(argv[5]),bits=stoi(argv[6]);
    chk(n<=256&&0<=e&&e<n&&0<=first&&first<end&&end<=packed::count);
    chk(1<=nt&&nt<=4&&16<=bits&&bits<=23);
    rlimit lim{6200ull<<20,6200ull<<20};chk(!setrlimit(RLIMIT_AS,&lim));
    auto start=chrono::steady_clock::now();
    Blocks blocks(n,argc==8?argv[7]:".work/p");
    init();U edge=border(e);
#ifdef MIXED_BILL
    rates.setup();
#endif
    vector<Work> wk;wk.reserve(nt);for(int k=0;k<nt;k++)wk.emplace_back(bits);
    vector<Entry> data;data.reserve(5500000);
    vector<I> ptr;ptr.reserve(3800002);
    cout<<"slice,groups,old,new,cross,inner,peak,unique,visits,special,Li,Lc,Ui,Uc,Gi,Gc,G0"
#ifdef MIXED_BILL
      <<",A38,B38,A39,B39"
#endif
      <<endl;
    auto flush=[&](){
        if(!data.size())return;
        long m=ptr.size();ptr.push_back(I(data.size()));
        int chunk=m>100000?512:m>512?16:1;
        #pragma omp parallel for schedule(dynamic,chunk) num_threads(nt)
        for(long i=0;i<m;i++)wk[omp_get_thread_num()].round(data.data()+ptr[i],data.data()+ptr[i+1],edge);
        data.clear();ptr.clear();
    };
    for(int s=first;s<end;s++){
        for(auto&w:wk)w.stat=Stats{};
        U prev=0,k=0;
        U labels=blocks.range(s,s+1,[&](int,const Entry& x){
            if(prev!=x.q){
                if(data.size()>=3800000)flush();
                k=0;prev=x.q;ptr.push_back(I(data.size()));
            }
            chk(++k<=1600000&&data.size()<data.capacity());
            chk(x.p/2%x.a==0&&x.p/2%x.b==0);
            data.push_back(x);
        });
        flush();
        Stats out;for(const auto&w:wk)out.merge(w.stat);
        chk(out.old+out.fresh==labels);
        out.print(s);
        rusage ru{};getrusage(RUSAGE_SELF,&ru);
        cerr<<"slice "<<s<<" labels "<<labels<<" visits "<<out.visits<<" peak unique "<<out.unique
            <<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
            <<" peak KiB "<<ru.ru_maxrss<<endl;
    }
}
#endif
