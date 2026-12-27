// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/tangent_mass.cpp -o .work/tangent_mass && .work/tangent_mass .work/rays2b.bin
#define RAYDATA_LIBRARY
#include "raydata.cpp"
#include <limits>
using W=__uint128_t;
string digits(W v){
    string s;
    do {s.push_back('0'+v%10);v/=10;}while(v);
    reverse(s.begin(),s.end());
    return s;
}
struct Total{
    W a=0,b=0,c=0,d=0;
    u32 n=0,l=0,h=0,mind=numeric_limits<u32>::max(),maxd=0;
    void add(Record t){
        u32 D=lcm(t.h,t.g);
        check(t.p>=7&&t.q>2&&D&&D<=t.p/2&&(t.p-1)%(2*D)==0);
        u32 e=31-__builtin_clz(t.p);
        check((1u<<e)<=t.p&&(t.p>>e)==1);
        W v=((W)e*e<<64)/D;
        a+=v; c+=e; d+=D; b+=(W(1)<<64)/D;
        l=min(l?l:t.p,t.p);h=max(h,t.p);
        mind=min(mind,D);maxd=max(maxd,D);
        n++;
    }
    void show(int i){
        if(n)cout<<i<<" "<<n<<" "<<l<<" "<<h<<" "<<mind<<" "<<maxd<<" "<<digits(a)<<" "<<digits(b)<<" "<<digits(c)<<" "<<digits(d)<<"\n";
    }
};
int main(int argc,char**argv){
    check(argc==2);
    Total sums[8];
    ifstream in(argv[1],ios::binary);check(bool(in));
    Record t;u32 previous=0;
    while(in.read((char*)&t,sizeof(t))){
        check(previous<=t.q);previous=t.q;
        int i=t.q<=3?1:t.q<=31?2:t.q<=97?3:t.q<=997?4:t.q<=9973?5:t.q<=1000000?6:7;
        sums[i].add(t);sums[0].add(t);
    }
    check(in.eof()&&!in.gcount()&&sums[0].n);
    for(int i=0;i<8;i++)sums[i].show(i);
}
