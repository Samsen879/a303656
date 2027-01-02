// Here: g++ -O3 -std=c++17 -Wall -Wextra code/concentrated.cpp -lgmpxx -lgmp -o .work/concentrated && .work/concentrated 2000000 32 80
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <cstdint>
#include <stdexcept>
#include <string>
#include <algorithm>
using namespace std;
using U=uint64_t;
using D=unsigned __int128;
constexpr U R=U(1)<<56;
static void check(bool ok){if(!ok)throw logic_error("table bounds");}
static string show(D n){
    string s;do{s+=char('0'+(n%10));n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
static U rational(int p,int k){
    mpz_class a,b=mpz_class(1)<<224;
    mpz_ui_pow_ui(a.get_mpz_t(),p,k);
    b/=a;
    mpz_root(b.get_mpz_t(),b.get_mpz_t(),4);
    check(mpz_fits_ulong_p(b.get_mpz_t()));
    U x=b.get_ui()+1;
    check(0<x&&x<=R/2);
    return x;
}
struct Series{
    const int N,u;
    vector<U> t,x,y,h,w;
    vector<D> total;
    const U S;
    Series(int u,int L,int bits):N(2*u*L),u(u),t(N+1),x(N+1),y(N+1),h(N+1),w(N+1),
              total(L+1),S(U(1)<<bits){t[0]=S;}
    // returns the positive powers only, the zero power is added by caller
    void geom(vector<U>& out,const vector<U>& in,U r,int b){
        check(in[0]<(U(1)<<62));
        out[0]=(D(in[0])*r+R-r-1)/(R-r);
        for(int i=1;i<=min(N,b);i++)out[i]=out[0];
        for(int i=b+1;i<=N;i++){
            out[i]=(D(in[i-b]+out[i-b])*r+R-1)>>56;
        }
    }
    void step(int p,int b,U a,U c,U z){
        check(t[0]<(U(1)<<60));
        geom(x,t,a,b);
        geom(y,t,c,b);
        geom(h,x,c,b);
        for(int i=0;i<=N;i+=2*u){
            D m=D(h[i])*(p<=31?4:3);
            total[i/(2*u)]+=m;
        }
        for(int i=0;i<=N;i++)w[i]=t[i]+x[i]+y[i];
        geom(h,w,z,2*b);
        check(x[0]+y[0]+h[0]<(U(1)<<61));
        if(p<=31)for(int i=0;i<=N;i++)t[i]+=(4*(x[i]+y[i]+h[i])+2)/3;
        else for(int i=0;i<=N;i++)t[i]+=2*(x[i]+y[i]+h[i]);
    }
};
int main(int argc,char**argv){
    check(argc==4);int Q=stoi(argv[1]),u=stoi(argv[2]),L=stoi(argv[3]);
    check(3<=Q&&Q<=30000000&&1<=u&&u<=256&&1<=L&&L<=600);
    vector<bool> composite(Q+1);
    mpz_class v;int count=0;
    Series aa(u,L,50),ab(u,L,52),bb(u,L,52),full(u,L,36);
    for(int p=3;p<=Q;p+=2)if(!composite[p]){
        if(p<=Q/p)for(int i=p*p;i<=Q;i+=2*p)composite[i]=true;
        count++;mpz_ui_pow_ui(v.get_mpz_t(),p,u);
        int b=mpz_sizeinbase(v.get_mpz_t(),2);
        U x=rational(p,4),y=rational(p,5),z=rational(p,6);
        aa.step(p,b,z,z,x);
        ab.step(p,b,z,y,y);
        bb.step(p,b,y,y,z);
        full.step(p,b,x,x,x);
    }
    cout<<"# "<<Q<<" "<<u<<" "<<L<<" "<<count;
    for(const auto& c:{&aa,&ab,&bb,&full})cout<<" "<<c->S<<" "<<c->t[0];
    cout<<"\nlog2D,aa,ab,bb,full\n";
    for(int l=0;l<=L;l++){
        cout<<l;
        for(const auto& c:{&aa,&ab,&bb,&full})cout<<","<<show(c->total[l]);
        cout<<"\n";
    }
}
