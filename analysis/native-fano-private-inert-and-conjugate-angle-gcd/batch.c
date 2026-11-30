#include <stdio.h>
#include <stdlib.h>
#include <gmp.h>

static mpz_t *tree;
static unsigned leaves, count;
static const unsigned primes[] = {3,5,7,11,13,17,19,23};

static void visit(unsigned i, const mpz_t r) {
    mpz_t x,g,h;
    mpz_inits(x,g,h,NULL);
    if (i < leaves) {
        for (unsigned j=2*i; j<=2*i+1; ++j) {
            mpz_mul(x,tree[j],tree[j]);
            mpz_mod(g,r,x);
            visit(j,g);
        }
    } else if (i-leaves < count) {
        if (!mpz_divisible_p(r,tree[i])) exit(4);
        mpz_divexact(x,r,tree[i]);
        mpz_gcd(g,x,tree[i]);
        mpz_set(x,tree[i]);
        for (;;) {
            mpz_gcd(h,x,g);
            if (mpz_cmp_ui(h,1)==0) break;
            mpz_divexact(x,x,h);
        }
        unsigned witness=0;
        for (unsigned j=0; j<sizeof(primes)/sizeof(*primes); ++j) {
            unsigned p=primes[j], v=mpz_fdiv_ui(x,p), square=0;
            for (unsigned a=0; a<=p/2; ++a)
                if (a*a%p==v) square=1;
            if (!square) { witness=p; break; }
        }
        mpz_divexact(h,tree[i],x);
        mpz_tdiv_q_2exp(h,h,mpz_scan1(h,0));
        gmp_printf("%u %d %zu %u %lu %Zx\n", i-leaves,
                   mpz_perfect_square_p(x), mpz_sizeinbase(x,2),
                   witness, mpz_fdiv_ui(x,4), h);
    }
    mpz_clears(x,g,h,NULL);
}

int main(void) {
    if (scanf("%u",&count)!=1 || !count) return 1;
    for (leaves=1; leaves<count; leaves*=2) {}
    tree=malloc(2*leaves*sizeof(mpz_t));
    if (!tree) return 2;
    for (unsigned i=1; i<2*leaves; ++i) mpz_init_set_ui(tree[i],1);
    for (unsigned i=0; i<count; ++i)
        if (!mpz_inp_str(tree[leaves+i],stdin,16) ||
            mpz_sgn(tree[leaves+i])<=0) return 3;
    for (unsigned i=leaves-1; i; --i)
        mpz_mul(tree[i],tree[2*i],tree[2*i+1]);
    visit(1,tree[1]);
    for (unsigned i=1; i<2*leaves; ++i) mpz_clear(tree[i]);
    free(tree);
}
