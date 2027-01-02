// Here: g++ -O3 -std=c++17 -Wall -Wextra code/independent.cpp -lgmpxx -lgmp -o .work/independent && .work/independent 2000000 64 160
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
constexpr U S=U(1)<<52;
static void check(bool ok){if(!ok)throw logic_error("table bounds");}
static string show(D n){
    string s;do{s+=char('0'+(n%10));n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
int main(int argc,char**argv){
    check(argc==4);int Q=stoi(argv[1]),u=stoi(argv[2]),L=stoi(argv[3]);
    check(3<=Q&&Q<=30000000&&1<=u&&u<=256&&1<=L&&L<=600);
    int N=L*u;
    vector<bool> composite(Q+1);
    vector<U> t(N+1,0),g(N+1,0);
    vector<D> total(L+1,0);
    t[0]=S;
    mpz_class v;int count=0;
    for(int p=3;p<=Q;p+=2)if(!composite[p]){
        if(p<=Q/p)for(int i=p*p;i<=Q;i+=2*p)composite[i]=true;
        count++;
        mpz_ui_pow_ui(v.get_mpz_t(),p,u);
        int b=mpz_sizeinbase(v.get_mpz_t(),2);
        check(t[0]<(U(1)<<61));
        g[0]=(t[0]+p-2)/(p-1);
        for(int i=1;i<=min(b,N);i++)g[i]=g[0];
        for(int i=b+1;i<=N;i++){
            g[i]=(t[i-b]+g[i-b]+p-1)/p;
        }
        for(int l=0;l<=L;l++){
            D x=g[l*u];
            D w=x*x*(p<=31?4:3);
            check(total[l]+w>=total[l]);total[l]+=w;
        }
        if(p<=31)for(int i=0;i<=N;i++)t[i]+=(4*g[i]+2)/3;
        else for(int i=0;i<=N;i++)t[i]+=2*g[i];
    }
    cout<<"# "<<Q<<" "<<u<<" "<<L<<" "<<count<<" "<<S<<" "<<t[0]<<"\n";
    cout<<"log2D,partial_three_times_scaled_square\n";
    for(int l=0;l<=L;l++)cout<<l<<","<<show(total[l])<<"\n";
}
