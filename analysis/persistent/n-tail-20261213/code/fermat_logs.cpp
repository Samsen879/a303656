// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/fermat_logs.cpp -o .work/flogs && timeout 100 .work/flogs .work/rays2b.bin
#define RAYDATA_LIBRARY
#include "raydata.cpp"
using W=__uint128_t;
u64 lower40(u32 p){
    check(p>1);
    u32 h=31-__builtin_clz(p);
    u64 x=u64(p)<<(62-h),v=h;
    for(int k=0;k<40;k++){
        W a=W(x)*x;
        bool b=(a>>125)!=0;
        x=a>>(62+unsigned(b));
        v=2*v+unsigned(b);
    }
    check((x>>62)==1);
    return v;
}
string digits(W v){
    string s;
    do {s.push_back('0'+v%10);v/=10;}while(v);
    reverse(s.begin(),s.end());
    return s;
}
int main(int argc,char**argv){
    check(argc==2);
    if(string(argv[1])=="test"){
        u32 p;
        while(cin>>p)cout<<p<<" "<<lower40(p)<<"\n";
        return 0;
    }
    ifstream in(argv[1],ios::binary);check(bool(in));
    Record t;u32 count=0;W sum=0;
    while(in.read((char*)&t,sizeof(t))){
        check(t.p>3&&t.p<2000000000&&t.p%4==3&&count<50000000);
        sum+=lower40(t.p);count++;
    }
    check(in.eof()&&!in.gcount()&&count);
    cout<<"flogs "<<count<<" "<<digits(sum)<<" "<<digits(sum+2*count)<<" "<<digits(sum>>40)<<" "<<digits((sum+2*count)>>40)<<"\n";
}
