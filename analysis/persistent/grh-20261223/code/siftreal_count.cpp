// Replay here: TMPDIR="$PWD/.work" bash code/siftreal_count.sh
#include <cassert>
#include <cstdint>
#include <ctime>
#include <gmpxx.h>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;
constexpr int Q=9973, first=251;
constexpr U X=((U(1)<<40)-1)/3;
int step(int p){
    // Least b with p^427 < 2^(40 b). All p here are odd and > 1.
    mpz_class x;
    mpz_ui_pow_ui(x.get_mpz_t(),p,427);
    int b=0;
    while(x>0){x>>=40;b++;}
    return b;
}
int main(){
    int R=1;
    while(U(R+1)*(R+1)<=X)++R;
    assert(X/first<(U(1)<<31));
    vector<unsigned> low(R+1,1),high(R+1,1);
    low[0]=0;
    const int off=step(3),top=467-step(first)-off;
    vector<U> poly(top+1);
    poly[0]=1;
    vector<bool> composite(Q+1);
    U total=0;
    cout<<"q,step,threshold,all,below,eligible\n";
    for(int p=3;p<=Q;p+=2)if(!composite[p]){
        for(int i=p;i<=Q/p;i+=2)composite[i*p]=true;
        const int b=step(p);
        for(int h=b;h<=top;h++)poly[h]+=poly[h-b];
        // Odd smooth-number counts at x and at floor(X/k).
        for(int x=p;x<=R;x++)low[x]+=low[x/p];
        int k=R;
        U v=X/p;
        if(v>=(U(1)<<32)){
            for(;k>=first&&k>R/p;k--)high[k]+=low[v/k];
        }else{
            for(;k>=first&&k>R/p;k--)high[k]+=low[unsigned(v)/k];
        }
        for(;k>=first;k--)high[k]+=high[k*p];
        if(p<first)continue;
        int threshold=p<=503?468:p<=4001?460:452;
        int t=threshold-1-b-off;
        assert(t<=top);
        U all=0;
        for(int h=0;h<=t;h++)all+=poly[h];
        U below=high[p];
        assert(below<=all);
        total+=all-below;
        cout<<p<<','<<b<<','<<threshold<<','<<all<<','<<below<<','<<all-below<<'\n';
    }
    cerr<<"total "<<total<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
