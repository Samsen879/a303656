// Here: bash code/ladder.sh
#define BRIDGE_GENERATOR_ONLY
#include "extend.cpp"
int main(){
    rlimit lim{512ull<<20,512ull<<20};chk(!setrlimit(RLIMIT_AS,&lim));
    constexpr Word width=1ull<<24;
#ifdef BRIDGE_44
    for(Word lo:{(1ull<<43)-width,1ull<<43,4200ull<<31,4352ull<<31,
                 4512ull<<31,(4608ull<<31)-width,(1ull<<44)-width}){
#elif defined(BRIDGE_43)
    for(Word lo:{(1ull<<42)-width,1ull<<42,2560ull<<31,3072ull<<31,
                 3584ull<<31,4000ull<<31,(1ull<<43)-width}){
#else
    for(Word lo:{10000000ull,1ull<<39,(1ull<<41)-width,1152ull<<31,
                 1536ull<<31,1900ull<<31,(1ull<<42)-width}){
#endif
        auto rows=generate_rows(lo,lo+width);
        Word chk1=0,chk2=0,chk3=0;
        for(auto e:rows){
            chk1+=e.q;
            chk2+=e.a;
            chk3+=e.b;
        }
        cout<<lo<<' '<<rows.size()<<' '<<chk1<<' '<<chk2<<' '<<chk3<<endl;
    }
    cerr<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
