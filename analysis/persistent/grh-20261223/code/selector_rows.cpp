// From here: bash code/selector_rows.sh
#include "stream.hpp"
#include <iostream>
#include <sys/resource.h>
int main(){
    using namespace packed;
    rlimit lim{768ull<<20,768ull<<20};chk(!setrlimit(RLIMIT_AS,&lim));
    Blocks b(256);
    Word n=b.range(0,2,[&](int,const Entry &v){
        auto [q,p,a,c]=v;auto m=p/2;chk(m%a==0&&m%c==0);
        std::cout<<p<<','<<q<<','<<m/a<<','<<m/c<<'\n';
    });
    chk(n==46030);
}
