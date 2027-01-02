// Here: bash code/dyadic.sh, or bash code/tranches.sh with COST_SLICES
#include <gmpxx.h>
#ifdef COST_SLICES
#include <fstream>
#endif
#include <algorithm>
#include <array>
#include <ctime>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Z=mpz_class;
using Seq=vector<Z>;
constexpr int bits=224,J=112;
const Z S=Z(1)<<bits;
static void guard(bool x){if(!x)throw logic_error("Euler");}
static Z up(const Z& x,unsigned long d){
    Z y;mpz_cdiv_q_ui(y.get_mpz_t(),x.get_mpz_t(),d);return y;
}
static Z up(const Z& x,const Z& d){
    Z y;mpz_cdiv_q(y.get_mpz_t(),x.get_mpz_t(),d.get_mpz_t());return y;
}
static Z scale(const Z& x,unsigned long k){
    Z y;mpz_cdiv_q_2exp(y.get_mpz_t(),x.get_mpz_t(),k);return y;
}
static void geom(const Seq& t,Seq& a,int b,int p){
    int m=int(t.size());
    mpz_cdiv_q_ui(a[0].get_mpz_t(),t[0].get_mpz_t(),p-1);
    for(int i=1;i<min(m,b+1);i++)a[i]=a[0];
    for(int i=b+1;i<m;i++){
        mpz_add(a[i].get_mpz_t(),t[i-b].get_mpz_t(),a[i-b].get_mpz_t());
        mpz_cdiv_q_ui(a[i].get_mpz_t(),a[i].get_mpz_t(),p);
    }
}
// P0 at finite primes, with the same grid on both logarithms.
#ifdef COST_SLICES
static ofstream trace;
static void emit(int bound,const Seq& a){
    trace<<bound;
    for(auto& z:a)trace<<","<<z;
    trace<<"\n";
    guard(bool(trace));
}
#endif
static Seq front(int Q,int u,int L,Seq& partial){
    int N=L*2*u;
    vector<bool> comp(Q+1);
    Seq t(N+1),x(N+1),y(N+1),w(N+1);
    t[0]=S;
    Z v;int ct=0;
#ifdef COST_SLICES
    int prev=0;
#endif
    for(int p=3;p<=Q;p+=2)if(!comp[p]){
        if(p<=Q/p)for(int z=p*p;z<=Q;z+=2*p)comp[z]=true;
#ifdef COST_SLICES
        for(int b:{5,37,101,251,401,601,1001,2001,5001,9974,30001,100001}){
            if(prev<b&&p>=b)emit(b,partial);
        }
        prev=p;
#endif
        ++ct;mpz_ui_pow_ui(v.get_mpz_t(),p,u);
        int b=mpz_sizeinbase(v.get_mpz_t(),2);
        geom(t,x,b,p);geom(x,y,b,p);
        for(int i=0;i<=L;i++)partial[i]+=(p<=31?4:3)*y[i*2*u];
        for(int i=0;i<=N;i++)w[i]=t[i]+2*x[i];
        geom(w,y,2*b,p);
        for(int i=0;i<=N;i++){
            if(p<=31)t[i]+=up(4*(2*x[i]+y[i]),3UL);
            else t[i]+=4*x[i]+2*y[i];
        }
    }
#ifdef COST_SLICES
    emit(Q,partial);
#endif
    Seq a(2*L+1);
    for(int i=0;i<=2*L;i++)a[i]=t[i*u];
    cout<<"# "<<Q<<" "<<u<<" "<<L<<" "<<ct<<" "<<S<<" "<<a[0];
    cerr<<"first "<<ct<<" odd primes "<<double(clock())/CLOCKS_PER_SEC<<" CPU s\n";
    return a;
}
static Seq exponential(int k){
    int hi[]={1000,841,708,595};
    const Z d=Z(1000)<<(k/4);
    const Z f=2*(100*d+162*hi[k%4]);
    Seq m(J+1),a(J+1);a[0]=S;
    for(int j=1;j<=J;j++){
        Z r=0;
        for(int v=0;v<=j;v++){
            r+=scale(S,k*(max(v,j-v)-1));
        }
        m[j]=j*up(r*f,100*d*k);
        Z c=0;
        for(int l=1;l<=j;l++)mpz_addmul(c.get_mpz_t(),m[l].get_mpz_t(),a[j-l].get_mpz_t());
        a[j]=up(scale(c,bits),static_cast<unsigned long>(j));
    }
    return a;
}
static Seq block(const Seq& a,int k){
    Seq z=exponential(k),v(z);
    int b=k+1;
    for(int j=J-1;j>=0;j--)v[j]+=v[j+1];
    Seq t(a.size());
    for(int i=0;i<int(a.size());i++){
        Z c=0;int j=0,r=i;
        for(;j<=J&&r>0;j++,r-=b)
            mpz_addmul(c.get_mpz_t(),z[j].get_mpz_t(),a[r].get_mpz_t());
        if(j<=J)mpz_addmul(c.get_mpz_t(),v[j].get_mpz_t(),a[0].get_mpz_t());
        t[i]=scale(c,bits)+scale(a[0],2*(J+1)-5);  // G(4) <= 32
    }
    guard(is_sorted(t.rbegin(),t.rend()));
    return t;
}
static Seq primaries(const Seq& a,int k){
    Seq t(a.size());int b=k+1;
    t[0]=up(a[0]<<k,(Z(1)<<k)-1);
    for(int i=1;i<int(a.size());i++)t[i]=a[i]+scale(t[max(0,i-b)],k);
    return t;
}
int main(int argc,char**argv){
#ifdef COST_SLICES
    guard(argc==6);
    trace.open(argv[5]);
    guard(bool(trace));
#else
    guard(argc==5);
#endif
    int h=stoi(argv[1]),u=stoi(argv[2]),L=stoi(argv[3]),K=stoi(argv[4]);
    guard(16<=h&&h<=22&&u>0&&u<=64&&L>0&&L<=2500&&K>=32&&K<=500);
    Seq small(L+1),large(L+1);
    Seq a=front(1<<h,u,L,small);
    for(int k=h;k<K;k++){
        int hi[]={1000,841,708,595};
        a=block(a,k);
        Seq t=primaries(primaries(a,k),k);
        Z d=Z(1000)<<(k/4);
        for(int l=0;l<=L;l++){
            large[l]+=up(3*t[max(0,2*l-2*(k+1))]*(722*d+1530*hi[k%4]),(1000*k*d)<<k);
        }
#ifdef COST_SLICES
        for(int b:{21,24,28,32,40,48,64,80,120,240})
            if(k+1==b)emit(-b,large);
#endif
    }
#ifdef COST_SLICES
    trace.close();guard(bool(trace));
#endif
    cout<<" "<<K<<" "<<a[0]<<" "<<J<<"\nlog2D,small,large\n";
    for(int l=0;l<=L;l++)cout<<l<<","<<small[l]<<","<<large[l]<<"\n";
    cerr<<"complete "<<double(clock())/CLOCKS_PER_SEC<<" CPU s\n";
}
