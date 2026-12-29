// From here: bash code/selplus.sh 272 3 13
#include "stream.hpp"
#include <iostream>
#include <sys/resource.h>
int main(int argc,char**argv){
    using namespace packed;
    chk(argc==2);int last=std::stoi(argv[1]);
    chk(256<=last&&last<=(1<<(maxbits-31)));
    rlimit lim{1450ull<<20,1450ull<<20};chk(!setrlimit(RLIMIT_AS,&lim));
    Blocks b(last,".work/lo",0);Word old=0;
    Word n=b.range(0,2,[&](int,const Entry &v){
        auto [q,p,a,c]=v;auto m=p/2;chk(a&&c&&m%a==0&&m%c==0&&q<=31);
        if(p<(1ull<<39))old++;
        std::cout<<p<<','<<q<<','<<m/a<<','<<m/c<<'\n';
    });
    chk(old==46030&&n>=old&&n<=655360);std::cerr<<old<<" "<<n<<std::endl;
}
