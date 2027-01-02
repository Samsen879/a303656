// Here: bash code/spaced.sh 4096 4100 sample
#pragma once
#include <fstream>
struct Spacing {
    // When q*d >= 2^32, keep the leading four bits for this cell.
    static constexpr int bins=1+11*8;
    Big energy[bins];
    static int bin(U x){
        if(x<(U(1)<<32))return 0;
        int lg=63-__builtin_clzll(x);
        chk(lg<43);
        return 1+8*(lg-32)+int(x>>(lg-3))-8;
    }
    void add(U q,U d,U j,U y){
        chk(q>=3&&d&&q<=(U(1)<<43)/d);
        energy[bin(q*d)].term(j,y,y);
    }
    void emit(ostream& f,int s,const Big& control)const{
        Big total;
        for(int z=0;z<bins;z++){
            auto& a=energy[z];
            if(!(a.x[0]|a.x[1]|a.x[2]|a.x[3]))continue;
            f<<s<<" "<<z<<" "<<a.str()<<"\n";
            total.merge(a);
        }
        chk(total.str()==control.str());
        f.flush();chk(f.good());
    }
};
