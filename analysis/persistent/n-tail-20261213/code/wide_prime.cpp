// Here: TMPDIR="$PWD/.work" g++ -O3 -Wall -Wextra -std=c++17 code/wide_prime.cpp -o .work/wide && timeout 200 .work/wide .work/rays2b.bin 11900000000
#define RAYDATA_LIBRARY
#include "raydata.cpp"
using W=__uint128_t;
string digits(W n){
    string s;do{s.push_back(n%10+'0');n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
struct TestGroup{
    u64 c=0,low=-1,high=0,q0=-1,active=0,maxc=0,maxtop=0;
    W energy=0,weighted=0,equations=0,total=0,F=0,R3=0,R15=0,loss=0;
    void clear(){
        if(active>maxc){maxc=active;maxtop=q0;}
        active=0;
    }
    void add(Record t,u64 scale){
        auto p=t.p;auto D=std::lcm(t.h,t.g);
        check(p>3&&p<2000000000&&D&&p>2*D&&D%t.q==0&&(p-1)%(2*D)==0);
        if(q0!=t.q){clear();q0=t.q;}
        active++;c++;
        u64 l=31-__builtin_clz(p);
        u64 m=scale*l/D;
        energy+=(W(l)*l<<64)/D;
        total+=l;
        F+=(W(1)<<64)/p;
        weighted+=m*l;
        R3+=(W(std::gcd((p-1)/2,3u))<<64)/p;
        R15+=(W(std::gcd((p-1)/2,15u))<<64)/p;
        equations+=W(D)*m*(m+1)/2;
        W add=W(D)*m*(m+1)/2*(84+38*m);
        check(~W(0)-loss>=add);loss+=add;
        low=min(low,m);high=max(high,m);
    }
    void show(const char*s){
        if(!c)return;
        clear();
        cout<<s<<" "<<c<<" "<<low<<" "<<high<<" "<<digits(total)<<" "<<digits(energy)
            <<" "<<digits(weighted)<<" "<<digits(equations)<<" "<<digits(F)<<" "<<digits(R3)
            <<" "<<digits(R15)<<" "<<maxc<<" "<<maxtop<<" "<<digits(loss)<<"\n";
    }
};
int main(int argc,char**argv){
    check(argc==3);u64 scale=stoull(argv[2]);check(scale>0&&scale<=30000000000ul);
    ifstream in(argv[1],ios::binary);check(bool(in));
    Record t;u32 last=0;
    TestGroup a,b,c,all;
    while(in.read((char*)&t,sizeof(t))){
        check(t.q>=last&&t.p>3&&t.p<2000000000&&t.p%4==3);
        last=t.q;
        all.add(t,9810000000);
        if(u64(t.q)*t.q<=t.p)continue;
        a.add(t,scale);
        if(t.h%t.q==0&&t.g%t.q==0){
            b.add(t,scale);
            u32 X=1u<<(31-__builtin_clz(t.p));
            if(u64(t.q)*t.q>4ULL*X)c.add(t,scale);
        }
    }
    check(in.eof()&&!in.gcount());
    all.show("all");a.show("free");b.show("both");c.show("wide");
}
