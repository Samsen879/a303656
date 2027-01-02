// Here: bash code/censusold.sh 128 192
#include "packed.hpp"
#include <iostream>
#include <numeric>
#include <chrono>
#include <ctime>
#include <sys/resource.h>
using namespace std;
using namespace packed;
#include "critical.hpp"
int main(int argc,char**argv){
    chk(argc==4);
    int lo=stoi(argv[1]),hi=stoi(argv[2]);
    chk(lo>=128&&lo<hi&&hi<=256&&hi-lo<=64);
    auto t=chrono::steady_clock::now();
    critical::Census c;
    uint64_t n=0;
    for(int i=lo;i<hi;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                c.add(f.next(),38);
                ++n;
            }
        }
        cerr<<i<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<"\n";
    }
    c.save(argv[3],lo,hi,38,n,false);
    rusage m{};getrusage(RUSAGE_SELF,&m);
    cout<<lo<<" "<<hi<<" "<<n<<" "<<c.n<<" "<<c.hits.size()<<" "<<c.small<<" "<<c.high<<"\n";
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-t).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" rss "<<m.ru_maxrss<<endl;
}
