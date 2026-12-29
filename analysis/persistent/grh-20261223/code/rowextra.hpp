// Here: bash code/rowsrun.sh 1024 1025 sample
#pragma once
#include <cmath>
#include <sstream>
struct RowExtra {
    struct Cell {
        U n=0,top=0,winner=0,A=0,B0=0,t=0;
        B cost=0;
    };
    Cell g[10][5]{};
    static U gamma(U D,U k,U H){
        if(16*B(k)*k<=D||D==H)return 16;
        B y=41*41*41*B(k)*k;
        U z=U(cbrtl((long double)y/D));
        auto ok=[&](U t){return B(t)*t*t*D>=y;};
        while(!ok(z))z++;
        while(z&&ok(z-1))z--;
        chk(z>16&&ok(z)&&!ok(z-1));
        return min(z,16*(D/H));
    }
    void see(const Entry&e,U C,U D,U k,bool high){
        if(e.p<=(1ull<<41))return;
        U H=(e.p/2)/min(e.a,e.b);
        U G=gamma(D,k,H);
        if(G<=16)return;
        chk(high&&e.p<(1ull<<43)&&D>300001&&G<(1ull<<26));
        U q=e.q,r=D,L=1,R=1;
        chk(q>1&&D%q==0);
        do{r/=q;}while(r%q==0);
        U Q=D/r;
        auto inc=[&](U l){
            chk(l<q);L*=l<=31?4:2;R*=l<=31?3:1;
        };
        for(U l=3;l*l<=r;l+=2)if(r%l==0){
            inc(l);
            do{r/=l;}while(r%l==0);
        }
        if(r>1)inc(r);
        chk(L<=(1ull<<20)&&R<=59049);
        B a=(B(L)<<56)*(G*G-256)/(B(Q)*D*R);
        chk(a<(B(1)<<64)-1);
        U price=U(a)+1;
        int s=(q>3)+(q>31)+(q>97)+(q>997)+(q>9973)+(q>99991)
                +(q>999983)+(q>9999991)+(q>99999989);
        int c=(C>1)+(C>31)+(C>511)+(C>4095);
        auto& v=g[s][c];
        v.n++;v.cost+=price;
        chk(v.cost>=price);
        if(price>v.top){v.top=price;v.winner=e.p;v.A=e.a;v.B0=e.b;v.t=G;}
    }
    string report()const{
        ostringstream out;
        for(int s=0;s<10;s++)for(int c=0;c<5;c++){
            auto& v=g[s][c];
            out<<s<<" "<<c<<" "<<v.n<<" "<<wide(v.cost)<<" "<<v.top<<" "
               <<v.winner<<" "<<v.A<<" "<<v.B0<<" "<<v.t<<"\n";
        }
        return out.str();
    }
};
