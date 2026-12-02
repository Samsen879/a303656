// Independent continued-fraction scanner, reading exact integer sectors.
#include <gmpxx.h>
#include <iostream>
#include <vector>
using Z = mpz_class;

int main() {
    Z T, r;
    unsigned sectors;
    if (!(std::cin >> T >> r >> sectors) || sectors != 729) return 1;
    Z s, cutoff = Z(1) << 40334;
    mpz_sqrt(s.get_mpz_t(), T.get_mpz_t());
    if (s*s == T) return 2;
    unsigned long total=0, hits=0, eligible=0;
    for (unsigned j=0;j<sectors;++j) {
        Z D, R, a, cur, next, quotient, n, u, v, tmp, g;
        if (!(std::cin >> D >> R) || R<0 || R>=D || (R*R-T)%D!=0 || r%D!=0) return 3;
        Z scale=r/D, high=D<<202, low=D<<194;
        u=-R;
        v=D;
        cur=0;
        next=1;
        for (unsigned i=0;;++i) {
            a=(s+u)/v;
            n=a*cur+next;
            if (n>=cutoff) break;
            u=a*v-u;
            tmp=T-u*u;
            mpz_tdiv_qr(quotient.get_mpz_t(),g.get_mpz_t(),tmp.get_mpz_t(),v.get_mpz_t());
            if (quotient<=0 || g!=0 || quotient<low) return 4;
            v.swap(quotient);
            ++total;
            if(v<high) {
                ++hits;
                mpz_gcd(g.get_mpz_t(),v.get_mpz_t(),scale.get_mpz_t());
                bool ok=g==1 && n*scale<cutoff;
                mpz_gcd(g.get_mpz_t(),n.get_mpz_t(),D.get_mpz_t());
                ok=ok&&g==1;
                eligible+=ok;
                std::cout<<j<<" "<<i<<" "<<D<<" "<<v<<" "<<ok<<"\n";
            }
            cur.swap(next);
            cur.swap(n);
        }
    }
    std::cout<<"counts "<<total<<" "<<hits<<" "<<eligible<<"\n";
}
