// Here: bash code/qgrant.sh 1024 4096 3001 3517
#include "qdirect.hpp"
#ifdef GRANT_SIEVE
#include "qmask.hpp"
using masked::wheel;
#endif
using namespace direct;
namespace {
constexpr int W=255;
constexpr U den=3486784401ull; // 3^20
constexpr int width=(W+1)/2;
struct Row{
    U cnt=0,kept=0,hits=0;
    T value[width]{};
    void add(U w,T v){
        must(w%2==1 && w<=W);
        T &u=value[w>>1];
        u+=v;
        must(u>=v);
        ++hits;
#ifdef GRANT_SIEVE
        wheel.add(w,v);
#endif
    }
};
static Row G[4096];
constexpr char table[]="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
void code(T x){
    // numerator in units of 2^-72. Truncate mantissa, always down.
    must(x<(T(1)<<64));U u=x;
    I k=u?max(0,64-__builtin_clzll(u)-18):0;
    I r=(k<<18)|(u>>k);
    must(r<(1u<<24));
    for(int b=18;b>=0;b-=6)cout<<table[(r>>b)&63];
}
struct Scan {
    Factor small[maxfac];
    U granted=0,hits=0;
    // b^2 I(f)^2 J(m), with m a power of f.
    static inline U local(U f,U m){
        U a=f<=31?4:2,b=f<=31?3:1;
        if(m==1)return a*a;
        if(m==f)return a*(b*f-a);
        return a*b*(m-m/f);
    }
    static void visit(Row& z,U w,T N,int n,const Factor* s){
        if(!n){z.add(w,N>>24);return;}
        U f=s->prime,m=s->power;
        while(true){
            U r=local(f,m);
            must(N<(T(1)<<126));
            T v=N*r;
            must(v/r==N);
            visit(z,w,v,n-1,s+1);
            if(m==1 || w*f>W)break;
            w*=f;m/=f;
        }
    }
    void operator()(U p,I q,U c,U d,int n,const Factor* s) {
        Row& z=G[p>>32];
        ++z.cnt;
        if(c>W||s[0].power!=q)return;
        ++z.kept;
#ifdef GRANT_SIEVE
        wheel.start(p);
#endif
        int t=0;U h=den;T N=(T(1)<<116)/(T(d)*d);
        must(N>0&&n>=1&&s[0].prime==q);
        U r=q;
        for(int i=1;i<n;i++){
            U f=s[i].prime,m=s[i].power;
            r*=m;
            if(f<=31){must(h%9==0);h/=9;}
            if(c*f<=W)small[t++]=s[i];
            else{
                U l=local(f,m);
                T a=N*l;must(a/l==N);N=a;
            }
        }
        must(N*h/h==N&&c*d==p/2&&r==d);
        visit(z,c,N*h,t,small);
    }
};
}
int main(int argc,char**argv){
#ifdef GRANT_SIEVE
    must(argc==6);
#else
    must(argc==5);
#endif
    auto beg=chrono::steady_clock::now();
    build();
    int a=stoi(argv[1]),b=stoi(argv[2]),c=stoi(argv[3]),d=stoi(argv[4]);
    must(a%2==0&&b%2==0&&a>=4&&c>W);
    must(c<d&&d<=2000001);
    auto first=lower_bound(primes,primes+npr,c);
    auto last=lower_bound(first,primes+npr,d);
    int count=int(last-first);
    must(count>0&&count<=(c>=1000001?1024:c>=500001?512:64));
#ifdef GRANT_SIEVE
    wheel.prepare(a,b);
#endif
    Scan run;
    // The rejection mask has 64 bits. Aggregation over at most sixteen
    // consecutive packets happens BEFORE rounding the output mantissas.
    Packet S;
    for(int off=0;off<count;off+=64) {
        int q0=off==0 ? c : int(first[off]);
        int q1=off+64<count ? int(first[off+64]) : d;
        Search part(a,b,q0,q1);
        must(part.nq==min(64,count-off));
        part.run(run);
        auto sum=[](U& n,U v){n+=v;must(n>=v);};
        sum(S.nY,part.nY);sum(S.trials,part.trials);
        sum(S.screened,part.screened);sum(S.fermat,part.fermat);
        sum(S.cert,part.cert);sum(S.omitted,part.omitted);sum(S.atq,part.atq);
        S.xs+=part.xs; // checksum in Z/(2^64)
    }
    cout<<"grant "<<a<<' '<<b<<' '<<c<<' '<<d<<' '<<W<<' '<<count<<'\n';
    S.stats();
    U cnt=0,kept=0,hits=0;T total=0;
    for(int i=a/2;i<b/2;i++){
        Row& z=G[i];cnt+=z.cnt;kept+=z.kept;hits+=z.hits;
        cout<<(2*i)<<' '<<z.cnt<<' '<<z.kept<<' '<<z.hits<<' ';
        for(T v:z.value) {
            auto y=(v/den)>>20;
            code(y);total+=y;must(total>=y);
        }
        cout<<'\n';
    }
    must(cnt==S.atq&&kept<=cnt&&hits>=kept);
    cout<<"end "<<cnt<<' '<<kept<<' '<<hits<<' '<<digits(total)<<"\n";
#ifdef GRANT_SIEVE
    wheel.save(argv[5]);
#endif
    resources(beg);
}
