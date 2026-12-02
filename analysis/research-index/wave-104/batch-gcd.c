#include <assert.h>
#include <gmp.h>
#include <stdio.h>

static void normalized_residues(mpz_t a, mpz_t b, const mpz_t mod,
                      const mpz_t g, const mpz_t height,
                      const mpz_t c, const mpz_t k, const mpz_t u,
                      const mpz_t w) {
    mpz_t wide, three, five, h, temp, exponent;
    mpz_inits(wide, three, five, h, temp, exponent, NULL);
    mpz_mul(wide, g, mod);
    mpz_set_ui(three, 3);
    mpz_set_ui(five, 5);
    mpz_powm(h, three, c, wide);
    mpz_powm(temp, five, c, wide);
    mpz_add(h, h, temp);
    mpz_add(h, h, height);
    mpz_add(exponent, k, u);
    mpz_powm(a, three, exponent, wide);
    mpz_powm(temp, five, u, wide);
    mpz_add(a, a, temp);
    mpz_sub(a, h, a);
    mpz_mod(a, a, wide);
    mpz_powm(b, three, k, wide);
    mpz_add(exponent, u, w);
    mpz_powm(temp, five, exponent, wide);
    mpz_add(b, b, temp);
    mpz_sub(b, h, b);
    mpz_mod(b, b, wide);
    assert(mpz_divisible_p(a, g) && mpz_divisible_p(b, g));
    mpz_divexact(a, a, g);
    mpz_divexact(b, b, g);
    mpz_clears(wide, three, five, h, temp, exponent, NULL);
}

int main(int argc, char **argv) {
    assert(argc == 7);
    mpz_t c, k, u, w, g, height, mod, a, b, f;
    mpz_inits(c, k, u, w, g, height, mod, a, b, f, NULL);
    assert(mpz_set_str(c,argv[1],10)==0);
    assert(mpz_set_str(k,argv[2],10)==0);
    assert(mpz_set_str(u,argv[3],10)==0);
    assert(mpz_set_str(w,argv[4],10)==0);
    assert(mpz_set_str(g,argv[5],10)==0);
    assert(mpz_set_str(height,argv[6],10)==0);
    assert(mpz_fits_ulong_p(u));
    for (unsigned long base=3; base<=5; base+=2) {
        for (int sign=-1; sign<=1; sign+=2) {
            mpz_ui_pow_ui(mod,base,mpz_get_ui(u));
            if (sign<0) mpz_sub_ui(mod,mod,1);
            else mpz_add_ui(mod,mod,1);
            normalized_residues(a,b,mod,g,height,c,k,u,w);
            if (base==3 && sign<0) {
                mpz_sub(f,b,a);
                mpz_gcd(f,f,mod);
                gmp_printf("S %Zd\n",f);
            }
            mpz_gcd(a,a,mod);
            mpz_gcd(b,b,mod);
            gmp_printf("%lu %d %Zd %Zd\n",base,sign,a,b);
        }
    }
    mpz_clears(c, k, u, w, g, height, mod, a, b, f, NULL);
    return 0;
}
