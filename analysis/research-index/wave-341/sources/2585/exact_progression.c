#include <gmp.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { CHUNK = 64 };

int main(void)
{
    mpz_t inventory, term, step, g, h, items[CHUNK];
    uint64_t size, lines=0, hits=0;
    mpz_inits(inventory, term, step, g, h, NULL);
    if (gmp_scanf("%Zd %Zd %Zd %" SCNu64, inventory, term, step, &size) != 4
        || mpz_sgn(inventory)<=0 || mpz_sgn(term)<=0 || mpz_sgn(step)<=0) return 2;
    for (unsigned i=0;i<CHUNK;++i) mpz_init(items[i]);
    for (uint64_t start=0;start<size;start+=CHUNK) {
        unsigned n = size-start<CHUNK ? (unsigned)(size-start) : CHUNK;
        mpz_set(h,term);
        for (unsigned i=0;i<n;++i) {
            mpz_set(items[i],term);
            mpz_add(term,term,step);
        }
        for (unsigned width=1;width<n;width*=2)
            for (unsigned i=0;i+width<n;i+=2*width)
                mpz_mul(items[i],items[i],items[i+width]);
        mpz_gcd(g,inventory,items[0]);
        ++lines;
        if (mpz_cmp_ui(g,1)!=0) {
            for (unsigned i=0;i<n;++i) {
                mpz_gcd(items[0],g,h);
                if (mpz_cmp_ui(items[0],1)!=0) {
                    gmp_printf("HIT %" PRIu64 " %Zd\n",start+i,items[0]);
                    ++hits;
                }
                mpz_add(h,h,step);
            }
        }
    }
    printf("END %" PRIu64 " %" PRIu64 " %" PRIu64 "\n",size,lines,hits);
    for (unsigned i=0;i<CHUNK;++i) mpz_clear(items[i]);
    mpz_clears(inventory,term,step,g,h,NULL);
    return 0;
}
