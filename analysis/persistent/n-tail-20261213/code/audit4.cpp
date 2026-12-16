// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/audit4.cpp -o .work/audit4 && timeout 3000 .work/audit4 .work/full4.bin 10000000 4000000000 >.work/audit4.csv
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using I=uint32_t;
using J=uint64_t;
void verify(bool v){if(!v)throw logic_error("bad invariant");}
struct Label{I p,l,h,g;};
static_assert(sizeof(Label)==16);

struct Bit{
    vector<J> b;
    explicit Bit(I n):b(n/64+1,0){}
    bool read(I t)const{return (b[t/64]>>(t%64))&1;}
    void mark(I t){b[t/64]|=J(1)<<(t%64);}
};
I modpow(I x,I e,I p){
    J r=1;
    for(I t=1u<<31;t;t>>=1){
        if(t>e)continue;
        r=(r*r)%p;
        if(e&t)r=(r*x)%p;
    }
    return I(r);
}
bool above(I n,int k,I h){
    J a=1;
    while(k-->0){
        a*=n;
        if(a>h)return true;
    }
    return false;
}
const int P[4]={12,6,4,3};
struct Window{
    J n=0,eq=0,f=0,ex[4]{},dis[4]{},co[4]{},sw[4]{};
    I largest=0,p0=0;
    void inc(I p,I h,I g,I c,I x){
        n++;eq+=h==g;f+=c==1;
        I A=(p-1)/2/h,B=(p-1)/2/g,u=min(A,B),v=gcd(A,B);
        verify(v==c);
        if(u>largest){largest=u;p0=p;}
        for(int j=0;j<4;j++){
            if(!above(u,P[j],x))continue;
            ex[j]++;
            dis[j]+=c==1;
            co[j]+=above(c,P[j],x);
            sw[j]+=h==g;
        }
    }
    void show(I j)const{
        if(!n)return;
        cout<<j<<","<<n<<","<<eq<<","<<f<<","<<largest<<","<<p0;
        for(int k=0;k<4;k++)cout<<","<<ex[k]<<","<<dis[k]<<","<<co[k]<<","<<sw[k];
        cout<<"\n";
    }
};

int main(int argc,char**argv){
    verify(argc==4);
    rlimit lim{600ull<<20,600ull<<20};verify(!setrlimit(RLIMIT_AS,&lim));
    I lo=stoul(argv[2]),hi=stoul(argv[3]);
    verify(lo>=4&&lo%4==0&&hi<=4000000000u&&hi>lo&&hi%4==0);
    auto start=chrono::steady_clock::now();
    auto t=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    ifstream in(argv[1],ios::binary);verify(bool(in));
    Bit composite(hi/2),seen(hi/4);vector<I> primes;
    composite.mark(0);
    for(J i=3;i*i<=hi;i+=2)if(!composite.read(i/2)){
        primes.push_back(i);
        for(J v=i*i;v<hi;v+=2*i)composite.mark(v/2);
    }
    cerr<<"sieve "<<t()<<"\n";
    array<Window,33> data{};
    Label z;I pl=0,pp=0;J num=0,numl=0,ps=0,row=0;I cnt=0;
    while(in.read(reinterpret_cast<char*>(&z),16)){
        auto [p,l,h,g]=z;
        verify(p>lo&&p<=hi&&p%4==3&&!composite.read(p/2)&&!seen.read(p/4));
        seen.mark(p/4);
        verify(l>=3&&l%2&&l<p&&!composite.read(l/2));
        verify(l>pl||(l==pl&&p>pp));
        if(l!=pl){numl++;ps+=J(cnt)*cnt;cnt=0;}
        cnt++;pl=l;pp=p;
        I M=(p-1)/2;
        verify(h&&g&&M%h==0&&M%g==0&&modpow(9,h,p)==1&&modpow(25,g,p)==1);
        I D=h/gcd(h,g)*g,s=D;
        verify(M%D==0&&D%l==0);
        auto check=[&](I f){
            verify(f<=l);
            if(h%f==0){verify(modpow(9,h/f,p)!=1);row++;}
            if(g%f==0){verify(modpow(25,g/f,p)!=1);row++;}
            do{s/=f;}while(s%f==0);
        };
        check(l);
        for(I f:primes){
            if(f*f>s)break;
            if(s%f==0)check(f);
        }
        if(s>1)check(s);
        verify(s==1);
        I j=31-__builtin_clz(p);
        data[j].inc(p,h,g,M/D,1u<<j);
        data[32].inc(p,h,g,M/D,1u<<j);
        num++;
        if(num%10000000==0)cerr<<num<<" "<<t()<<"\n";
    }
    verify(in.eof()&&in.gcount()==0);
    for(I i=lo/4;i<hi/4;i++)verify(seen.read(i)!=composite.read(2*i+1));
    ps+=J(cnt)*cnt;
    cout<<"audit,"<<lo<<","<<hi<<","<<num<<","<<numl<<","<<ps<<","<<row<<"\n";
    for(I j=0;j<data.size();j++)data[j].show(j);
    rusage r{};getrusage(RUSAGE_SELF,&r);cerr<<"elapsed "<<t()<<" KiB "<<r.ru_maxrss<<"\n";
}
