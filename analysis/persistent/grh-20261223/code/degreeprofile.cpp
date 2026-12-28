// Here: bash code/degreeprofile.sh 0 32 0
#include "packed.hpp"
#include <chrono>
#include <ctime>
#include <iostream>
#include <numeric>
#include <unordered_map>
#include <sys/resource.h>
#include <gmpxx.h>
using namespace std;
using namespace packed;
using U=Word;
using B=__uint128_t;
using Z=mpz_class;
Z big(B x){return (Z(U(x>>64))<<64)+U(x);}
string wide(B x){return big(x).get_str();}
#include "splitrows.hpp"
constexpr U scale=59049, js=U(1)<<32;
struct Cell {
    B n=0,x=0;
    U J=0,count=0;
    void add(U w,B c,U t){
        chk(!J||J==t);
        J=t;count++;
        chk(n+c>n&&c<=B(-1)/w&&x+c*w>x);
        n+=c;x+=c*w;
    }
};
struct Table {
    U all=0,rare=0,terms=0,keys=0;
    B sum=0,base=0;
    unordered_map<U,Cell> T;
    void enter(const Entry&e,int j,const vector<unsigned>&pr){
        all++;
        U C=gcd(e.a,e.b),X=U(1)<<j,M=e.p/2;
        auto high=[&](U u){return u>=128||u*u*u*u*u*u>X;};
        if(!high(C))return;
        ++rare;
        chk(M%e.a==0&&M%e.b==0&&M%C==0);
        U m=(B(X)<<32)/e.p;
        chk((U(1)<<31)<=m&&m<(U(1)<<32));
        for(U u:SplitRows::divs(C))if(high(u)){
            terms++;sum+=B(m)*u;base+=u;
            U a=M/u;
            chk(a<(U(1)<<32)&&a%2);
            struct Prod { U d,J; };
            Prod buf[2048]={{1,js}};
            int n=1;U I=scale;
            auto factor=[&](U t){
                int z=n;
                for(int i=0;i<z;i++)T[buf[i].d*t].add(m,B(I)*u,buf[i].J);
                keys+=z;
                U A=t<=31?4:2,B0=t<=31?3:1;
                chk(I%B0==0);
                I=I/B0*A;
                for(U w=1;a%t==0;a/=t){
                    U old=w;w*=t;
                    U f=w==t?t*B0-A:(w-old)*B0;
                    for(int i=0;i<z;i++){
                        U j0=buf[i].J;
                        chk(n<2048&&j0%A==0&&B(j0/A)*f<=~U(0));
                        buf[n++]={buf[i].d*w,j0/A*f};
                    }
                }
            };
            for(U t:pr){
                if(t*t>a)break;
                if(a%t==0)factor(t);
            }
            if(a>1)factor(a);
            chk(a==1);
        }
    }
    void write(int j){
        Z L[2]{};U n=0;
        for(auto&pair:T){
            auto&v=pair.second;
            chk(v.J&&v.count);
            n+=v.count;
            Z x=big(v.x),y=x+big(v.n);
            L[0]+=x*x*v.J;L[1]+=y*y*v.J;
        }
        chk(n==keys);
        cout<<j<<" "<<all<<" "<<rare<<" "<<terms<<" "<<keys<<" "<<T.size()
            <<" "<<wide(sum)<<" "<<wide(sum+base)<<" "<<L[0]<<" "<<L[1]<<"\n";
    }
};
int main(int argc,char**argv){
    chk(argc==4);
    unsigned a=stoul(argv[1]),b=stoul(argv[2]);U limit=stoull(argv[3]);
    chk(a<b&&b<=256&&(!limit||(a==0&&b==1&&10000000<limit&&limit<=(1u<<24))));
    vector<unsigned> pr;
    vector<bool> marked(1<<16);
    for(U t=3;t<marked.size();t+=2)if(!marked[t]){
        pr.push_back(t);
        for(U x=t*t;x<marked.size();x+=t)marked[x]=1;
    }
    chk(pr.size()==6541);
    auto start=chrono::steady_clock::now();
    Table H[39]{};
    for(unsigned i=a;i<b;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();if(limit&&e.p>limit)continue;
                int j=63-__builtin_clzll(e.p);chk(23<=j&&j<=38);
                H[j].enter(e,j,pr);
            }
        }
        if(i%8==7){
            U n=0;for(auto&g:H)n+=g.T.size();
            cerr<<i+1<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" keys "<<n<<endl;
        }
    }
    for(int j=23;j<=38;j++)if(H[j].all)H[j].write(j);
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" RSS "<<r.ru_maxrss<<endl;
}
