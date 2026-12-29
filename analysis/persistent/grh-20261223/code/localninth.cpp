// Here: bash code/localninth.sh
#include <cassert>
#include <cstdint>
#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;
using U=uint64_t;
using V=__uint128_t;
U narrow(V n){assert(n<(V(1)<<64));return U(n);}
int main(int argc,char**argv) {
    assert(argc==2);
    int K=stoi(argv[1]);
    assert(K==1024||K==512);
    int size=400*K+1;
    vector<U> x(size),y(size);
    x[0]=U(1)<<28;
    // The integer recurrence implements multiplication by
    // (1+511*w*z^l)/(1-w*z^l), w in units of 2^(-50).
    int p,prev=31,l;U w;
    int count=0;
    while(cin>>p>>l>>w){
        assert(prev<p&&p<=4096&&l>=5*K&&l<12*K&&w<(U(1)<<50));
        prev=p;++count;
        for(int n=0;n<l;n++)y[n]=x[n];
        for(int n=l;n<size;n++){
            V t=(V(511)*x[n-l]+y[n-l])*w;
            y[n]=narrow(V(x[n])+((t+(V(1)<<50)-1)>>50));
        }
        x.swap(y);
    }
    assert(cin.eof()&&count==553);
    V mass=0,best=0,a=0;
    int j=0;
    for(int n=0;n<size;++n){
        mass+=x[n];a+=x[n];
        if(n>=K+81)a-=x[n-K-81];
        if(a>best){best=a;j=n;}
    }
    cout<<K<<" "<<count<<" "<<prev<<" "<<narrow(mass)<<" "<<narrow(best)<<" "<<j<<endl;
}
