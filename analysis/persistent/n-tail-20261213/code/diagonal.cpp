// Here: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/diagonal.cpp -lgmpxx -lgmp -o .work/diagonal && .work/diagonal 10000000 2000000000 3000 long > .work/diag_long.txt
// Enumerate the specified smooth p-1 window. Floating point only chooses the trial vector.
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <gmpxx.h>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <utility>
#include <vector>
using namespace std;
using U=uint64_t;
using Big=__uint128_t;
constexpr U B=66,A=21,cap=23500000;
#define check(ok) do{if(!(ok))throw logic_error("diagonal check line "+to_string(__LINE__));}while(false)
U plus_checked(U a,U b){check(b<=~U(0)-a);return a+b;}
U pw(U a,U n,U m){
    U x=1;
    if(m<(1ull<<32)){
        for(;n;n>>=1){if(n&1)x=x*a%m;a=a*a%m;}
    }else{
        for(;n;n>>=1){if(n&1)x=Big(x)*a%m;a=Big(a)*a%m;}
    }
    return x;
}
vector<U> orders,primes;
struct Row{
    U m,c,L;
    double price;
    vector<pair<int,int>> idx;
};
struct Cell{
    int l,d=0;
    double I;
    vector<double> v,h,rho,a;
    vector<U> code,mass;
    explicit Cell(int p):l(p),I(p<=31?4./3:2){}
    void init(){
        v.resize(d+1);h.resize(d+1);rho.resize(d+1);a.resize(d+1);
        mass.assign(d+1,0);code.resize(d+1);
        for(int j=0;j<=d;j++){v[j]=pow(double(l),-j*.5);a[j]=I*v[j];}
    }
    void update(){
        for(int i=0;i<=d;i++){
            double s=0;
            for(int j=0;j<=d;j++)s+=((i||j)?a[abs(i-j)]:1)*v[j];
            h[i]=s/v[i];rho[i]=0;
        }
    }
    void advance(double tot){
        double sum=0;for(int j=1;j<=d;j++)sum+=rho[j];
        rho[0]=max(tot-sum,0.);
        for(int j=0;j<=d;j++)v[j]*=pow(max(1e-40,rho[j]/tot/(v[j]*v[j]*h[j])),.35);
        double x=*max_element(v.begin(),v.end());
        check(isfinite(x)&&x>0);
        for(auto& z:v)z=max(1e-22,z/x);
    }
    void choose(){
        for(int j=0;j<=d;j++){
            double y=h[j]/h[0];
            check(isfinite(y)&&y>0);
            code[j]=max<U>(1,U(min(y,1024.)*(1ull<<A)+.5));
        }
        check(code[0]==(1ull<<A));
    }
};
U powint(U q,int k){U x=1;while(k--){check(x<=~U(0)/q);x*=q;}return x;}
void emit(size_t l,size_t r,int iters){
    const int I=orders[l]>>50;
    const U q=primes.at(I);
    vector<Row> data;
    vector<Cell> cells;
    for(int i=0;i<I;i++)cells.emplace_back(primes[i]);
    for(size_t i=l,j;i<r;i=j){
        j=i+1;while(j<r&&(orders[i]>>6)==(orders[j]>>6))j++;
        U m=(orders[i]>>6)&((1ull<<44)-1);
        U L=powint(q,orders[j-1]&63),c=0;
        for(size_t k=i;k<j;k++){
            U z=powint(q,orders[k]&63);
            check(L%z==0);
            c=plus_checked(c,L/z);
        }
        Row row{m,c,L,(q<=31?4./3:1)*(double(c)/L)*(double(c)/L)/m,{}};
        U z=m;
        for(int k=0;z>1;k++){
            check(k<I);
            if(z%primes[k]!=0)continue;
            int e=0;do{z/=primes[k];e++;}while(z%primes[k]==0);
            row.idx.emplace_back(k,e);
            cells[k].d=max(cells[k].d,e);
        }
        data.push_back(move(row));
    }
    for(auto& s:cells)s.init();
    for(int it=0;it<=iters;it++){
        for(auto& s:cells)s.update();
        if(it==iters)break;
        double tot=0;
        for(const auto& row:data){
            double y=row.price;
            for(auto [i,j]:row.idx)y*=cells[i].h[j]/cells[i].h[0];
            for(auto [i,j]:row.idx)cells[i].rho[j]+=y;
            tot+=y;
        }
        for(auto& s:cells)s.advance(tot);
    }
    for(auto& s:cells)s.choose();
    // From here on the certificate uses integers only. A dyadic lower weight per row.
    Big tot=0;
    for(const auto& row:data){
        mpz_class num=row.c,den=row.L;
        num*=row.c; num*=(q<=31?4:1); num<<=B;
        den*=row.L; den*=row.m; den*=(q<=31?3:1);
        for(auto [i,j]:row.idx){num*=cells[i].code[j];den<<=A;}
        num/=den;
        check(num>=0&&num.fits_ulong_p());
        U w=num.get_ui();
        if(!w)continue;
        tot+=w;
        for(auto [i,j]:row.idx)cells[i].mass[j]=plus_checked(cells[i].mass[j],w);
    }
    check(tot<=~U(0));
    cout<<"q "<<q<<" "<<r-l<<" "<<data.size()<<" "<<U(tot)<<"\n";
    for(auto& s:cells)for(int j=1;j<=s.d;j++)if(s.mass[j])
        cout<<s.l<<" "<<j<<" "<<s.code[j]<<" "<<s.mass[j]<<"\n";
}
int main(int argc,char**argv){
    if(argc<5||argc>6)throw invalid_argument("lo hi Q eq|long [steps]");
    static_assert(sizeof(unsigned long)==8);
    U lo=stoull(argv[1]),hi=stoull(argv[2]),Q=stoull(argv[3]);
    bool eq=string(argv[4])=="eq";
    check(eq||string(argv[4])=="long");
    int iters=argc==6?stoi(argv[5]):8;
    check(0<=iters&&iters<=50&&lo<hi&&hi<=(1ull<<40)&&lo%4==0&&hi%4==0);
    check(3<=Q&&Q<=10000&&lo>=10000&&lo>Q&&lo>hi/lo);
    rlimit lim{304ull<<20,304ull<<20};
    check(!setrlimit(RLIMIT_AS,&lim));
    U root=1;while(root<=hi/root)root++;
    for(U p=3;p<=max(root,Q);p+=2){
        bool pr=true;
        for(auto q:primes){if(q>p/q)break;if(p%q==0){pr=false;break;}}
        if(pr)primes.push_back(p);
    }
    auto start=chrono::steady_clock::now();
    auto seconds=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    orders.reserve(cap);
    U inert=0,smooth=0;
    for(U base=lo/4;base<hi/4;){
        U end=min(hi/4,base+(U(1)<<18));
        vector<uint8_t> composite(end-base);
        vector<U> rough(end-base);
        for(U i=base;i<end;i++)rough[i-base]=2*i+1;
        for(U q:primes){
            if(q>Q&&q*q>4*end)break;
            U mod=q%4==1?(3*q-3)/4:(q-3)/4;
            check((4*mod+3)%q==0);
            for(U i=base+(mod+q-base%q)%q;i<end;i+=q)composite[i-base]=1;
            if(q>Q)continue;
            for(U i=base+((q-1)/2+q-base%q)%q;i<end;i+=q)if(!composite[i-base]){
                U& z=rough[i-base];do{z/=q;}while(z%q==0);
            }
        }
        for(U i=base;i<end;i++)if(!composite[i-base]){
            inert++;
            if(rough[i-base]!=1)continue;
            smooth++;
            U p=4*i+3,t=2*i+1,h=t,g=t;
            int top=-1;
            for(int j=0;t>1;j++){
                U q=primes.at(j);
                check(q<=Q);
                if(t%q)continue;
                do{t/=q;}while(t%q==0);
                while(h%q==0&&pw(9,h/q,p)==1)h/=q;
                while(g%q==0&&pw(25,g/q,p)==1)g/=q;
                if(eq&&h!=g)break;
                if(h%q==0||g%q==0)top=j;
            }
            if(eq&&h!=g)continue;
            U D=lcm(h,g);
            if(D!=max(h,g))continue;
            check(top>=0&&top<16384&&D>1&&(p-1)%(2*D)==0);
            U q=primes[top],m=D,a=0;
            while(m%q==0){m/=q;a++;}
            check(a&&a<64&&m<(1ull<<44)&&orders.size()<cap);
            orders.push_back((U(top)<<50)|(m<<6)|a);
        }
        base=end;
    }
    cerr<<"inert "<<inert<<" smooth "<<smooth<<" chosen "<<orders.size()<<" time "<<seconds()<<"\n";
    sort(orders.begin(),orders.end());
#ifdef DIAGONAL_SPOOL
    check(eq);
    cout.write(reinterpret_cast<const char*>(orders.data()),sizeof(U)*orders.size());
    check(bool(cout));
#else
    cout<<"data "<<lo<<" "<<hi<<" "<<Q<<" "<<(eq?"eq":"long")<<" "<<A<<" "<<B<<" "<<iters<<" "<<inert<<" "<<smooth<<" "<<orders.size()<<"\n";
    for(size_t i=0,j;i<orders.size();i=j){
        j=i+1;while(j<orders.size()&&(orders[i]>>50)==(orders[j]>>50))j++;
        emit(i,j,iters);
    }
#endif
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"wall "<<seconds()<<" peak KiB "<<ru.ru_maxrss<<"\n";
}
