// Here: g++ -std=c++17 -Wall -Wextra -O3 code/unpack4.cpp -o .work/unpack4 && .work/unpack4 | sha256sum
#include "packed.hpp"
#include <array>
#include <cstdlib>
using packed::chk;
struct Row{uint32_t p,q,h,g;};
static_assert(sizeof(Row)==16);
int main(){
    packed::Reader a(".work/p0.pack"),b(".work/p1.pack");
    chk(a.head.lo==10000000 && a.head.hi==b.head.lo && b.head.hi==(1ull<<32));
    std::array<Row,32768> buf;
    size_t w=0,n=0;
    auto flush=[&](){
        chk(fwrite(buf.data(),sizeof(Row),w,stdout)==w);
        n+=w; w=0;
    };
    packed::Entry prev{};
    for(int s=0;s<packed::count;s++){
        a.start(s);b.start(s);
        packed::Entry x{},y{};
        bool l=false,r=false;
        while(a.left||b.left||l||r){
            if(!l&&a.left){x=a.next();l=true;}
            if(!r&&b.left){y=b.next();r=true;}
            bool from_a=!r||(l&&x<y);
            auto u=from_a?x:y;
            if(from_a)l=false;else r=false;
            chk(prev<u);prev=u;
            if(u.p>4000000000ull)continue;
            auto m=u.p/2;
            chk(u.p%4==3 && m%u.q==0 && m%u.a==0 && m%u.b==0);
            buf[w++]={uint32_t(u.p),uint32_t(u.q),uint32_t(m/u.a),uint32_t(m/u.b)};
            if(w==buf.size())flush();
        }
    }
    flush();chk(!fflush(stdout));
    chk(n==94650316);
    fprintf(stderr,"rows %zu bytes %zu\n",n,n*sizeof(Row));
}
