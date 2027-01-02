// Here: bash code/crossold.sh 0 1
#define BRIDGE_FRAMES
#include "packed.hpp"
#include <chrono>
#include <ctime>
#include <iostream>
#include <numeric>
#include <sys/resource.h>
using namespace std;
using namespace packed;
#include "crossdata.hpp"
int main(int argc,char**argv){
    chk(argc==4);
    int a=stoi(argv[1]),b=stoi(argv[2]);
    chk(0<=a&&a<b&&b<=256&&b-a<=32);
    auto start=chrono::steady_clock::now();
    crossdata::Group g;
    Word n=0;
    for(int k=a;k<b;k++){
        Reader f(path(".work/p",k));chk(f.head.lo==border(k)&&f.head.hi==border(k+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();n++;
                int j=63-__builtin_clzll(e.p);
                if(crossdata::accept(e,j))g.collect(e);
            }
        }
        cerr<<k<<" "<<n<<" "<<g.sel.size()<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    g.encode(a,b,n,false).write(argv[3]);
    cout<<a<<" "<<b<<" "<<n<<" "<<g.sel.size()<<endl;
    rusage m{};getrusage(RUSAGE_SELF,&m);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" rss "<<m.ru_maxrss<<endl;
}
