// Here: bash code/radialfilter.sh 2 (also 1 and 3).
#include <fstream>
bool extra_prime(int p,int R){
    if(R==105)return p==11||p==13||p==17;
    check(R==15015);
    return 17<=p&&p<=31; // caller provides primes
}
void filter_short(Table& t,const char* name){
    ifstream f(name,ios::binary);check(bool(f));
    uint32_t x=1;check(*(uint8_t*)&x==1);
    B total=0,sub=0;
    for(U& v:t.T){
        f.read((char*)&x,4);check(bool(f));
        U w=U(x)<<16;
        check(w<=v);
        total+=v;sub+=w;v-=w;
    }
    check(f.peek()==EOF&&total>sub&&sub);
    cerr<<"sum of cells "<<wide(total)<<" discount "<<wide(sub)<<endl;
}
