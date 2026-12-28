// Replay: bash code/rowsrun.sh 128 129 sample  (or bash code/rowsold.sh 0 32)
#pragma once
#include <cmath>
struct PairCash {
    U common=0,unequal=0,both=0,peak=0;
    B sumC=0,sumP=0,recC=0,recP=0,top=0;
    // Rounding down in a fixed denominator, checked by two integer comparisons.
    static U root(B x){
        chk((x>>126)==0);
        U z=U(std::sqrt((long double)x));
        chk(z>0&&z<(1ull<<63));
        while(B(z)*z>x)--z;
        while(B(z+1)*(z+1)<=x)++z;
        chk(B(z)*z<=x&&B(z+1)*(z+1)>x);
        return z;
    }
    void pay(int j,U M,U C,U D,B P,U n,bool ca,bool high){
        chk(23<=j&&j<=42&&M<(1ull<<j)&&M>=(1ull<<(j-1)));
        chk(C*D==M&&n>0&&D%n==0&&B(C)*C*(D/n)==P);
        if(ca){
            common++;
            sumC+=C;peak=max(C,peak);
            recC+=(1ull<<62)/D;
        }
        if(high){
            unequal++;
            both+=ca;
            top=max(P,top);
            sumP+=root(P<<40);
            recP+=root((B(1)<<124)/(B(D)*n));
        }
    }
    void save(ostream& out,int j)const{
        out<<j<<" "<<common<<" "<<unequal<<" "<<both<<" "<<peak<<" "<<wide(top)
           <<" "<<wide(sumC)<<" "<<wide(sumP)<<" "<<wide(recC)<<" "<<wide(recP)<<"\n";
    }
};
