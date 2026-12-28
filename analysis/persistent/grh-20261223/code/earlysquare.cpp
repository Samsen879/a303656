// Here: bash code/earlysquare.sh 0 32 0
#include "packed.hpp"
#include <iostream>
#include <string>
#include <numeric>
#include <map>
#include <chrono>
#include <ctime>
#include <sys/resource.h>
#include <unordered_map>
#include <gmpxx.h>
using namespace std;
using namespace packed;
using B=__uint128_t;
using U=Word;
using Z=mpz_class;
static Z large(B b){return (Z(U(b>>64))<<64)+U(b);}
static string wide(B b){return large(b).get_str();}
#include "paircash.hpp"
constexpr U scale=59049, jscale=U(1)<<32;
struct Sum {
    U n=0;
    B f=0;
    U extra=0;
    void enter(U y,U w) {
        B z=B(y)*w;
        chk(z>0&&f+z>f&&extra+w>extra);
        f+=z;extra+=w;n++;
    }
    Z a(int k)const{return large(f)+k*extra;}
};
struct Cell {
    Sum s[2]{};
    U J=0;
#ifdef GROUP_BY_EARLY
    U ell=0;
#endif
};
struct Tab {
    U n=0,ab=0;
    Z A[2]{};
    void add(const Sum&v,U J){
        if(!v.n)return;
        n+=v.n;ab++;
        for(int k=0;k<2;k++){
            Z f=v.a(k);
            A[k]+=f*f*J;
        }
    }
    void put(){cout<<" "<<n<<" "<<ab<<" "<<A[0]<<" "<<A[1];}
};
struct Win {
    U n=0;
    Sum L[2]{};
    unordered_map<U,Cell> T;
    void enter(const Entry&e,int j,const vector<unsigned>&prime){
        n++;
        U M=e.p/2;
        B P=B(e.a)*e.b;
        if(P<100000&&P*P*P<=M)return;
        chk(M%e.a==0&&M%e.b==0);
        U x=M/e.a,y=M/e.b,C=gcd(e.a,e.b);
        U H0=gcd(x,y), q=e.q;
        B H=B(x)*y;
        chk(B(H0)*H0<=H&&H*P==B(M)*M&&M/C%q==0&&H0<(U(1)<<32));
        U v=PairCash::root((B(1)<<124)/H);
        int c=(C>=128||C*C*C*C*C*C>(U(1)<<j));
        for(int k=0;k<=c;k++)L[k].enter(v,1);
        U a=H0;
        while(a%q==0)a/=q;
        // Generate d|N_{<ell}, recording J(d)*2^32 with it.
        struct Div {U d,w;};
        Div buf[2048]={{1,jscale}};int b=1;
        U I=scale;
        auto update=[&](U t){
            chk(t<q&&a%t==0);
            int h=b;
            for(int s=0;s<h;s++){
                auto&z=T[t*buf[s].d];
                chk(z.J==0||z.J==buf[s].w);z.J=buf[s].w;
                for(int k=0;k<=c;k++)z.s[k].enter(v,I);
#ifdef GROUP_BY_EARLY
                chk(z.ell==0||z.ell==t);z.ell=t;
#endif
            }
            U A=t<=31?4:2,B0=t<=31?3:1;
            chk(I%B0==0);I=I/B0*A;
            U z=1;
            while(a%t==0){
                U z0=z;z*=t;a/=t;
                U f=z==t?t*B0-A:(z-z0)*B0;
                for(int s=0;s<h;s++){
                    U w=buf[s].w;
                    chk(b<2048&&w%A==0&&B(w/A)*f<=(~U(0)));
                    buf[b++]={buf[s].d*z,w/A*f};
                }
            }
        };
        for(U t:prime){
            if(t*t>a)break;
            if(a%t==0)update(t);
        }
        if(a>1)update(a);
        chk(a==1);
    }
    void write(int j)const{
        map<U,Tab> H[2];
        for(const auto&[i,v]:T){
            int z=63-__builtin_clzll(i);
            chk(z>=1&&z<32&&v.J>0);
#ifdef GROUP_BY_EARLY
            // ell*q divides M, q>ell. The last prime need not divide N.
            chk(v.ell<(U(1)<<19)&&v.ell>1&&i%v.ell==0);
            z=int(v.ell);
#endif
            for(int k=0;k<2;k++)H[k][z].add(v.s[k],v.J);
        }
        cout<<"window "<<j<<" "<<n;
        for(int k=0;k<2;k++)cout<<" "<<L[k].n<<" "<<L[k].a(0);
        cout<<"\n";
        for(const auto&[i,t]:H[0])if(t.n){
            cout<<j<<" "<<i;
            for(int k=0;k<2;k++)H[k][i].put();
            cout<<"\n";
        }
    }
};
int main(int argc,char**argv){
    chk(argc==4);
    unsigned a=stoul(argv[1]),b=stoul(argv[2]);U limit=stoull(argv[3]);
    chk(a<b&&b<=256&&(!limit||(a==0&&b==1&&10000000<limit&&limit<=(1u<<24))));
    auto start=chrono::steady_clock::now();
    Win data[39]{};
    vector<unsigned> pr;
    vector<bool> marked(1<<16);
    for(U t=3;t<marked.size();t+=2)if(!marked[t]){
        pr.push_back(t);
        for(U i=t*t;i<marked.size();i+=t)marked[i]=1;
    }
    chk(pr.size()==6541);
    for(unsigned i=a;i<b;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();
                if(limit&&e.p>limit)continue;
                int j=63-__builtin_clzll(e.p);
                chk(23<=j&&j<=38);data[j].enter(e,j,pr);
            }
        }
        if(i%8==7){
            U t=0;for(auto&w:data)t+=w.T.size();
            cerr<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" keys "<<t<<endl;
        }
    }
    for(int j=23;j<=38;j++)if(data[j].n)data[j].write(j);
    rusage mem{};getrusage(RUSAGE_SELF,&mem);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" RSS "<<mem.ru_maxrss<<endl;
}
