/* Count target fibres by scanning the smaller coset at each target orbit. */
#include "x00p2_arithmetic.h"

#include <inttypes.h>
#include <stdio.h>

static int inert_prime(uint32_t p)
{
    if (p < 7 || p % 4 != 3)
        return 0;
    for (uint32_t q = 3; q * q <= p; q += 2)
        if (p % q == 0)
            return 0;
    return 1;
}

static uint32_t cycle_order(uint32_t base, uint32_t p)
{
    uint32_t h = 1;
    for (uint32_t x = base % p; x != 1; x = x * base % p)
        ++h;
    return h;
}

static int counts(uint32_t p, uint32_t g, uint32_t h, uint32_t a,
                  uint32_t k, uint32_t j, uint32_t b)
{
    uint32_t *result = calloc(p, sizeof *result);
    uint32_t *values = malloc(h * sizeof *values);
    unsigned char *present = calloc(p, sizeof *present);
    if (!result || !values || !present) {
        free(result);
        free(values);
        free(present);
        return 1;
    }
    for (uint32_t i = 0; i < h; ++i, a = a * g % p)
        values[i] = a;
    for (uint32_t i = 0; i < j; ++i, b = b * k % p)
        present[b] = 1;

    uint32_t step = modpow(g, h / gcd32(h, j), p);
    for (uint32_t z = 0; z < p; ++z) {
        if (result[z])
            continue;
        uint32_t count = 0;
        for (uint32_t i = 0; i < h; ++i) {
            uint32_t x = values[i];
            count += present[z >= x ? z - x : z + p - x];
        }
        /* Encode computed zero as 1 so every orbit is visited once. */
        uint32_t w = z;
        do {
            result[w] = count + 1;
            w = (uint32_t)((uint64_t)w * step % p);
        } while (w != z);
    }
    for (uint32_t z = 0; z < p; ++z)
        printf("%" PRIu32 "\n", result[z] - 1);
    free(result);
    free(values);
    free(present);
    return fflush(stdout) == EOF;
}

int main(int argc, char **argv)
{
    uint32_t p, c1, c2;
    if (argc != 4 || !parse_u32(argv[1], 1000000, &p) || !inert_prime(p)
        || !parse_u32(argv[2], 1, &c1) || !parse_u32(argv[3], 1, &c2)) {
        fputs("usage: x00p2_direct P C1 C2, inert prime P <= 1000000, class bits\n", stderr);
        return 2;
    }
    uint32_t h3 = cycle_order(9, p), h5 = cycle_order(25, p);
    uint32_t a = c1 ? 3 : 1, b = c2 ? 5 : 1;
    if (h3 <= h5)
        return counts(p, 9, h3, a, 25, h5, b);
    return counts(p, 25, h5, b, 9, h3, a);
}
