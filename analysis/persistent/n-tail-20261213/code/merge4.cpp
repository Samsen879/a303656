// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/merge4.cpp -o .work/merge4 && .work/merge4 .work/rays2b.bin .work/res4.bin .work/mres4.bin
#define RAYDATA_LIBRARY
#include "raydata.cpp"

struct Reader{
    Record x{};
    u64 n=0;
    ifstream f;
    u32 lo,hi;
    bool valid=false;
    Reader(char *path,u32 a,u32 b):f(path,ios::binary),lo(a),hi(b){
        check(bool(f));read_next();
    }
    void read_next(){
        Record y;
        if(!f.read(reinterpret_cast<char*>(&y),sizeof(y))){
            check(f.eof()&&f.gcount()==0);valid=false;return;
        }
        check(lo<y.p&&y.p<=hi&&y.p%4==3&&y.q>=3);
        check(!n||tie(x.q,x.p)<tie(y.q,y.p));
        n++;x=y;valid=true;
    }
};

int main(int argc,char**argv){
    check(argc==4);
    Reader a(argv[1],10000000,2000000000),b(argv[2],2000000000,4000000000u);
    ofstream o(argv[3],ios::binary);check(bool(o));
    while(a.valid||b.valid){
        auto &t=(!b.valid||(a.valid&&a.x.q<=b.x.q))?a:b;
        o.write(reinterpret_cast<const char*>(&t.x),sizeof(t.x));t.read_next();
    }
    o.close();check(bool(o));
    cout<<"counts "<<a.n<<" "<<b.n<<" "<<a.n+b.n<<"\n";
}
