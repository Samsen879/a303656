// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/fermat_rows.cpp -o .work/fermat_rows && timeout 600 .work/fermat_rows .work/rays2b.bin .work/frows.bin
#define RAYDATA_LIBRARY
#include "raydata.cpp"
#include <cstdint>
#include <limits>
struct FermatRow {u32 p,r;};
static_assert(sizeof(FermatRow)==8);
u32 fquot(u32 p,u32 a){
    u64 n=u64(p)*p,t=1,c=a;
    for(u32 d=p-1;d;d>>=1,c=__uint128_t(c)*c%n)
        if(d&1)t=__uint128_t(t)*c%n;
    check(t&&t%p==1);
    return u64((t-1)/p)*a%p;
}
int main(int argc,char**argv){
    if(argc!=3&&argc!=4)throw invalid_argument("rays output [limit]");
    auto start=chrono::steady_clock::now();
    u32 limit=argc==4?stoul(argv[3]):numeric_limits<u32>::max();
    ifstream in(argv[1],ios::binary);check(bool(in));
    ofstream out(argv[2],ios::binary);check(bool(out));
    u32 count=0,kept=0,both=0,nob=0;
    u64 sum=0;
    Record row;
    while(count<limit&&in.read((char*)&row,sizeof(row))){
        count++;
        u32 p=row.p;
        check(p>=7&&p%4==3&&p<2000000000);
        u32 a=fquot(p,9),b=fquot(p,25);
        if(!a){
            cout<<"omit "<<p<<" "<<b<<"\n";
            both+=!b;continue;
        }
        nob+=!b;
        FermatRow t{p,u32(u64(power(a,p-2,p))*b%p)};
        check(u64(a)*t.r%p==b);
        out.write((char*)&t,sizeof(t));
        sum+=t.r;
        kept++;
    }
    check(count&&((in.eof()&&!in.gcount())||count==limit));
    out.close();check(bool(out));
    cout<<"fermat_rows "<<count<<" "<<kept<<" "<<both<<" "<<nob<<" "<<sum<<"\n";
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" peak KiB "<<ru.ru_maxrss<<"\n";
}
