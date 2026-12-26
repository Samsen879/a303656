// Replay here: python3 -I -B -S code/bridge.py
// Integer prime/order code from the fixed baseline, including the deletion cross-checks.
#define ORDERS_LIBRARY
#include "../../n-tail-20261213/code/exterior.cpp"
#include <fstream>
#include <iomanip>
using namespace std;

int main(int argc, char **argv) {
    check(argc==2 || argc==3);
    const u64 hi=stoul(argv[1]);
    check(100<=hi && hi<=1000000000);
    rlimit cap={4300ul<<20,4300ul<<20};
    check(!setrlimit(RLIMIT_AS,&cap));
    auto time0=chrono::steady_clock::now();
    auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-time0).count();};
    composite.assign(hi/2+1,false); spf.assign(hi/4+1,0);
    for(u64 i=3;i<=hi/i;i+=2) if(!composite[i/2]) {
        for(u64 j=i*i;j<=hi;j+=2*i) {
            composite[j/2]=true;
            if(j<=hi/2 && !spf[j/2]) spf[j/2]=i;
        }
    }
    cerr<<"sieved "<<elapsed()<<endl;
    // List of D,p pairs.  Weight 7*ceil(log_2(p)) / 10 > log p.
    vector<pair<u32,u32>> ranked;
    ranked.reserve(hi/31+500);
    u64 count=0,total=0;
    for(u32 p=7;p<=hi;p+=4) if(!composite[p/2]) {
        u32 h=order(9,p),g=order(25,p);
        u64 D=(u64)h/gcd(h,g)*g;
        check(D>1 && (p-1)%(2*D)==0);
        u32 bits=32-__builtin_clz(p);
        check(bits<=30);
        ranked.emplace_back((u32)D,p);
        ++count;
        total+=7*bits;
        if(!(count%5000000))cerr<<count<<" "<<elapsed()<<endl;
    }
    cout<<"prefix "<<hi<<" "<<count<<" "<<total<<endl;
    if(argc==3) {
        ofstream out(argv[2],ios::binary);
        for(auto [D,p]:ranked) {
            out.write((char*)&D,4);
            out.write((char*)&p,4);
        }
        out.close();
        check(out.good());
    }
    cout<<"elapsed "<<elapsed()<<" peak KiB ";
    rusage used;
    check(!getrusage(RUSAGE_SELF,&used));
    cout<<used.ru_maxrss<<endl;
}
