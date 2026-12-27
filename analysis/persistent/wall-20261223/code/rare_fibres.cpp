// Replay in wall-20261223: python3 -I -B -S code/live_zero.py
#define ORDERS_LIBRARY
#include "../../n-tail-20261213/code/exterior.cpp"
using namespace std;

// Count the two signs at once. For a nonzero sum, its class modulo
// multiplication by the common subgroup is exactly its J-th power.
int main(){
    rlimit limit={3000ul<<20,3000ul<<20};
    check(!setrlimit(RLIMIT_AS,&limit));
    u32 p,h,g;
    while(cin>>p>>h>>g){
        const u32 J=gcd(h,g);
        check(p>5 && p<500000000 && p%4==3 && h>1 && g>1);
        check((p-1)%(2*h)==0 && (p-1)%(2*g)==0);
        vector<array<uint8_t,2>> histogram(p);
        u32 peak[2]={},witness[2]={};
        u64 total[2]={},zero[2]={};
        vector<u32> ys(g);
        u64 y=1;
        for(auto& j:ys){j=y;y=25*y%p;}
        check(y==1);
        u64 x=1;
        for(u32 i=0;i<h/J;++i){
            for(const auto b:ys){
                u32 z[2]={u32(x+b),u32(x+p-b)};
                for(int sign=0;sign<2;++sign){
                    if(z[sign]>=p)z[sign]-=p;
                    if(!z[sign]){++zero[sign];continue;}
                    auto &c=histogram[power(z[sign],J,p)][sign];
                    check(c<255);
                    ++c;
                    ++total[sign];
                    if(c>peak[sign]){
                        peak[sign]=c;
                        witness[sign]=z[sign];
                    }
                }
            }
            x=x*9%p;
        }
        check(zero[0]==0 && zero[1]==1);
        check(total[0]==u64(h/J)*g && total[0]==total[1]+1);
        cout<<p<<" "<<h<<" "<<g<<" "<<J<<" "<<total[0];
        for(int c=0;c<2;++c)cout<<" "<<peak[c]<<" "<<witness[c];
        cout<<endl;
    }
}
