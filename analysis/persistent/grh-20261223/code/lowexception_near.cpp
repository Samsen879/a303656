// Replay in this directory: bash code/lowexception_near.sh 37 241 12 24 21
// Positive sums over odd M with largest prime between 37 and 241.
// An Euler test is necessary only; all its survivors receive nonnegative charges.
#include <algorithm>
#include <array>
#include <cstdint>
#include <chrono>
#include <ctime>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using I=uint64_t;
using B=__uint128_t;
using Time=chrono::steady_clock;
static void check(bool b){if(!b)throw logic_error("near check");}
static string dec(B x){
    string s;
    do{s+=char('0'+x%10);x/=10;}while(x);
    reverse(s.begin(),s.end());return s;
}
static bool prime(int x){
    for(int p=2;p*p<=x;p++)if(x%p==0)return false;
    return x>=2;
}
struct Mod{
    I p,inv,one;
    explicit Mod(I m):p(m*2+1),one((I(0)-p)%p){
        I v=1;for(int i=0;i<6;i++)v*=2-p*v;inv=0-v;
    }
    inline I mul(I x,I y)const{
        B b=B(x)*y;
        I z=(b+B(I(b)*inv)*p)>>64;
        return z<p?z:z-p;
    }
    inline pair<I,I> powers(I x,I y,I e)const{
        I u=x,v=y;
        for(int i=62-__builtin_clzll(e);i>=0;i--){
            u=mul(u,u);v=mul(v,v);
            if((e>>i)&1){u=mul(u,x);v=mul(v,y);}
        }
        return {u,v};
    }
    I power(I x,I e)const{
        I u=x;
        for(int i=62-__builtin_clzll(e);i>=0;i--){
            u=mul(u,u);if((e>>i)&1)u=mul(u,x);
        }
        return u;
    }
};
static I gamma16(I D,I n,I t){
    I k=D/n;
    if(t==1||B(16)*k*k<=D)return 16;
    // For D >= 2^52 cancel k in r^3 D >= 41^3 k^2.
    // The branch test gives n < 4 sqrt(D) < 2^30.
    check(n<(I(1)<<30));
    I de=D<(I(1)<<52)?D:n;
    B z=B(41*41*41)*k*(D<(I(1)<<52)?k:1);
    I l=0,h=I(1)<<25;
    check(B(h)*h*h*de>=z);
    while(l+1<h){
        I m=(l+h)/2;
        if(B(m)*m*m*de>=z)h=m;else l=m;
    }
    return min(16*t,h);
}
constexpr int MAX=20;
struct Parts{
    int k=0,t[MAX]{};
    I z[MAX]{};
    inline void push(int p,I v){
        check(k<MAX);t[k]=p;z[k]=v;k++;
    }
    I leaf(const Mod& md,I x,int j)const{
        I r=1;
        while(x!=md.one){
            r*=t[j];if(r==z[j])break;
            x=md.power(x,t[j]);
        }
        return r;
    }
    pair<I,I> exact(const Mod& md,I a,I b,int l,int r,I m)const{
        if(l+1==r){
            check(m==z[l]);
            return {leaf(md,a,l),leaf(md,b,l)};
        }
        int h=(l+r)/2;
        I u=1;
        for(int i=l;i<h;i++)u*=z[i];
        I v=m/u;
        auto [x,y]=md.powers(a,b,v);
        auto [s,t0]=md.powers(a,b,u);
        auto [a1,b1]=exact(md,x,y,l,h,u);
        auto [a2,b2]=exact(md,s,t0,h,r,v);
        return {a1*a2,b1*b2};
    }
    B price(I D,I gam)const{
        I g=1;
        int small=0,large=0;
        bool top=false;
        for(int i=0;i<k;i++)if(D%t[i]==0){
            if(!top){top=true;continue;}
            if(t[i]<=31){small++;g*=3;}
            else large++;
        }
        check(small<=10&&2*small+large<=25&&gam<=(1u<<25));
        B num=B(gam)<<(76+2*small+large),den=B(D)*16*g;
        return (num+den-1)/den;
    }
};
struct Totals{
    I count=0,trial=0,euler=0,labels=0,cross=0,common=0,large=0,rows=0;
    B full=0,sieve=0;
    void add(const Mod& md,const Parts& f,bool exact){
        I M=(md.p-1)/2;
        euler++;
        B y;
        if(f.k==-1){
            static constexpr I pow3[]={1,3,9,27,81,243,729,2187,6561,19683,59049};
            int a=f.t[0],b=f.t[1];
            check(!exact&&0<=a&&a<=10&&b>=0&&2*a+b<=25);
            B den=B(M)*pow3[a];
            y=((B(1)<<(76+2*a+b))+den-1)/den;
        }else y=f.price(M,16);
        check(!__builtin_add_overflow(sieve,y,&sieve));
        if(!exact)return;
        auto [h,g]=f.exact(md,9*md.one%md.p,25*md.one%md.p,0,f.k,M);
        I n=gcd(h,g),D=h/n*g;
        check(D<=M&&M%D==0);
        int q=1;
        for(int i=0;i<f.k;i++)if(D%f.t[i]==0){q=f.t[i];break;}
        if(q<37)return;
        I gam=gamma16(D,n,D/max(h,g));
        B x=f.price(D,gam);
        check(!__builtin_add_overflow(full,x,&full));
        labels++;cross+=(q!=f.t[0]);common+=(D<M);large+=(gam>16);
    }
};
struct Bucket{
    Totals t;
    int fill=0;I M[4]{};Parts f[4];
    void batch(int j,bool exact){
        int n=fill;if(!n)return;
        for(int i=n;i<4;i++)M[i]=M[0];
        Mod md[4]={Mod(M[0]),Mod(M[1]),Mod(M[2]),Mod(M[3])};
        I y[4];
        for(int i=0;i<4;i++)y[i]=md[i].one*2%md[i].p;
        for(int b=j-2;b>=0;b--){
            for(int i=0;i<4;i++)y[i]=md[i].mul(y[i],y[i]);
            for(int i=0;i<4;i++){
                y[i]+=y[i]&(I(0)-((M[i]>>b)&1));
                if(y[i]>=md[i].p)y[i]-=md[i].p;
            }
        }
        for(int i=0;i<n;i++)if(y[i]==((md[i].p&7)==3?md[i].p-md[i].one:md[i].one))
            t.add(md[i],f[i],exact);
        fill=0;
    }
};
struct Sieve{
    static constexpr int R[]={15015,7429,899,1517,2021,3127,4087,5183,6557,8633};
    vector<unsigned char> tab[10];
    Sieve(){
        int p=3;
        for(int i=0;i<10;i++){
            int s=1;
            while(s<R[i]){
                while(!prime(p))p++;
                s*=p;p++;
            }
            check(s==R[i]);
            tab[i].resize(R[i]);
            for(int a=0;a<R[i];a++)tab[i][a]=gcd(a,R[i])==1;
        }
        check(p==98);
    }
    inline bool eligible(I p)const{
        int z=1;
        #pragma GCC unroll 10
        for(int i=0;i<10;i++)z&=tab[i][p%R[i]];
        return z;
    }
};
struct Search{
    int A,B1,L,H,E;I X,Y;
    vector<int> primes;
    Parts f;
    Sieve sieve;
    Bucket out[57];
    Search(int a,int b,int l,int h,int e):A(a),B1(b),L(l),H(h),E(e){
        check(a>=37&&a<=b&&b<=241&&l>=12&&l<h&&h<=56&&e>=12&&e<=h);
        X=I(1)<<L;Y=I(1)<<H;
        for(int p=3;p<=b;p+=2)if(prime(p))primes.push_back(p);
    }
    void test(I n){
        int j=64-__builtin_clzll(n);
        auto& o=out[j];o.t.count++;
        if(!sieve.eligible(2*n+1))return;
        o.t.trial++;
        int i=o.fill++;o.M[i]=n;
        o.f[i].k=f.k;
        copy_n(f.t,f.k,o.f[i].t);copy_n(f.z,f.k,o.f[i].z);
        if(o.fill==4)o.batch(j,j<=E);
    }
    void path(I n,int depth){
        if(n>X)test(n);
        for(int i=0;i<depth;i++){
            int p=primes[i];
            if(n*p>Y)break;
            for(I z=p;n*z<=Y;z*=p){
                f.push(p,z);
                path(n*z,i);
                f.k--;
            }
        }
    }
    // No order is needed in an all-sieve batch. Keep only the counts
    // of the two kinds of distinct prime below the largest one.
    void path_sieve(I n,int depth,int small,int large){
        if(n>X){
            int j=64-__builtin_clzll(n);
            auto& o=out[j];o.t.count++;
            if(sieve.eligible(2*n+1)){
                o.t.trial++;
                int i=o.fill++;o.M[i]=n;
                o.f[i].k=-1;o.f[i].t[0]=small;o.f[i].t[1]=large;
                if(o.fill==4)o.batch(j,false);
            }
        }
        for(int i=0;i<depth;i++){
            int p=primes[i];
            if(n*p>Y)break;
            for(I z=n*p;z<=Y;z*=p)
                path_sieve(z,i,small+(p<=31),large+(p>31));
        }
    }
    void run(){
        for(int i=0;i<int(primes.size());i++){
            int p=primes[i];
            if(p<A)continue;
            for(I z=p;z<=Y;z*=p){
                if(E<=L)path_sieve(z,i,0,0);
                else {f.push(p,z);path(z,i);f.k--;}
            }
            for(int j=L+1;j<=H;j++){
                auto& b=out[j];b.batch(j,j<=E);auto& t=b.t;
                cout<<"near "<<p<<" "<<j<<" "<<int(j<=E)<<" "<<t.count<<" "<<t.trial
                    <<" "<<t.euler<<" "<<t.labels<<" "<<t.cross<<" "<<t.common<<" "<<t.large
                    <<" "<<dec(t.full)<<" "<<dec(t.sieve)<<"\n";
                b.t=Totals();
            }
            cout.flush();
        }
    }
};
int main(int argc,char**argv){
    check(argc==6);auto start=Time::now();
    Search s(stoi(argv[1]),stoi(argv[2]),stoi(argv[3]),stoi(argv[4]),stoi(argv[5]));
    s.run();rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<argv[1]<<" "<<argv[2]<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(Time::now()-start).count()<<" RSS "<<r.ru_maxrss<<"\n";
}
