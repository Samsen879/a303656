// Replay here: python3 -I -B -S code/bridge.py Read D,p output of prefix_ranks, compute prefix determinant moments.
#include <algorithm>
#include <cstdint>
#include <chrono>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <sys/resource.h>
using namespace std;
using u32=uint32_t;using u64=uint64_t;using u128=__uint128_t;
static void check(bool ok){if(!ok)throw logic_error("failed prefix check");}
constexpr u64 scale=1ull<<40;
static u64 up(u64 x,u64 y){return x/y+(x%y!=0);}
int main(int argc,char**argv){
    check(argc==4);
    const u64 hi=stoul(argv[1]), lim=hi/2, last=min(lim,250000ul);
    check(100<=hi&&hi<=1000000000);
    rlimit cap={4300ul<<20,4300ul<<20};
    check(!setrlimit(RLIMIT_AS,&cap));
    auto time0=chrono::steady_clock::now();
    auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-time0).count();};
    ifstream in(argv[2],ios::binary);
    // W[k] before transform bounds 10 L_k. V[k] bounds 2^40 L_k/k.
    vector<u32> W(lim/2+1);
    vector<u64> V(lim/2+1);
    vector<bool> composite(lim/2+1);
    u32 D,p,prev=3;
    u64 all=0,nr=0;
    while(in.read((char*)&D,4)){
        check((bool)in.read((char*)&p,4));
        check(p>prev&&p<=hi&&p%4==3&&1<D&&D<=lim&&(p-1)%(2*D)==0);
        u64 w=7*(32-__builtin_clz(p));
        all+=w;
        ++nr;
        check(W[D/2]+w<=UINT32_MAX);
        W[D/2]+=w;
        u64 v=up(w*scale,10*(u64)D);
        check(UINT64_MAX-V[D/2]>=v);
        V[D/2]+=v;
        prev=p;
    }
    check(in.eof());
    if(hi==1000000000)check(nr==25424041&&all==5133522604);
    cerr<<"Read "<<nr<<" "<<elapsed()<<endl;
    // W[0] is kept separately. Check every addition.
    u64 w0=0;
    for(u64 r=3;r<=lim;r+=2) if(!composite[r/2]) {
        if(r<=lim/r)for(u64 x=r*r;x<=lim;x+=2*r)composite[x/2]=true;
        for(u64 a=(lim/r-1)/2;a>0;--a){
            u64 j=(a*2+1)*r/2;
            check(UINT32_MAX-W[a]>=W[j] && UINT64_MAX-V[a]>=V[j]);
            W[a]+=W[j];
            V[a]+=V[j];
        }
        w0+=W[r/2];
        check(UINT64_MAX-V[0]>=V[r/2]);
        V[0]+=V[r/2];
    }
    check(w0==all&&W[0]==0);
    cerr<<"zeta "<<elapsed()<<endl;
    // H[k] (stored in V) upper bounds 1000 Psi_k. Check results fit in selected widths.
    u64 mx=0,where=0;
    for(u64 k=1;k<=lim;k+=2) {
        u128 v=(u128)V[k/2]*k*1000;
        check(v<scale*(u128)10000000);
        u64 h=(v+scale-1)/scale;
        V[k/2]=h;
        if(h>mx) {mx=h;where=k;}
    }
    cerr<<"max Psi*1000 "<<mx<<" at "<<where<<" "<<elapsed()<<endl;
    ofstream out(argv[3]);
    u64 largest=0,wi=0;
    for(u64 e=1;e<=last;e+=2) {
        // Xi_e <= sum_{j odd} Psi_{ej}^2/j.  Round up each summand on the 10^-9 grid.
        u64 sum=0;
        for(u64 d=1;d<=lim/e;d+=2) {
            u64 h=V[d*e/2];
            if(h){u64 v=up(h*h*1000,d);check(UINT64_MAX-sum>=v);sum+=v;}
        }
        u64 xi=up(sum,1000000000ull);
        if(xi>largest){largest=xi;wi=e;}
        out<<e<<" "<<(e==1?w0:W[e/2])<<" "<<V[e/2]<<" "<<xi<<"\n";
    }
    out.close();
    check(out.good());
    rusage used;
    check(!getrusage(RUSAGE_SELF,&used));
    cout<<"prefix "<<hi<<" "<<nr<<" tenths "<<w0<<" Psi*1000 "<<mx<<" "<<where<<" Xi "<<largest<<" "<<wi<<" elapsed "<<elapsed()<<" peak KiB "<<used.ru_maxrss<<endl;
}
