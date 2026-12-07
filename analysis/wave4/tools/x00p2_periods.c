/* Segmented inert-prime census and simultaneous factorization of (p-1)/2. */
#include "x00p2_arithmetic.h"

#include <inttypes.h>
#include <stdio.h>
#include <string.h>

enum { SEGMENT = 65536, ROOT = 31623 };

struct item {
    uint32_t remaining, h3, h5, top, top_pp;
};

static unsigned char composite[SEGMENT];
static struct item state[SEGMENT];
static char output_buffer[65536];

static uint32_t max32(uint32_t a, uint32_t b) { return a > b ? a : b; }

static void remove_factor(struct item *s, uint32_t p, uint32_t q)
{
    s->h3 = reduce_order(9, p, s->h3, q);
    s->h5 = reduce_order(25, p, s->h5, q);
    uint32_t shared = s->h3 % q == 0 ? s->h3 : s->h5;
    if (shared % q == 0) {
        uint32_t power = 1, a = s->h3, b = s->h5;
        while (a % q == 0 || b % q == 0) {
            power *= q;
            a = a % q == 0 ? a / q : 1;
            b = b % q == 0 ? b / q : 1;
        }
        s->top = max32(s->top, q);
        s->top_pp = max32(s->top_pp, power);
    }
}

static size_t base_primes(uint32_t x, uint32_t *primes)
{
    unsigned char marked[ROOT] = {0};
    size_t count = 0;
    for (uint32_t q = 3; q * q <= x; q += 2) {
        if (marked[q])
            continue;
        primes[count++] = q;
        for (uint32_t i = q * q; i < ROOT; i += 2 * q)
            marked[i] = 1;
    }
    return count;
}

/* Seek the first index with lo + 4*i = residue mod q. */
static uint32_t first_index(uint32_t lo, uint32_t q, uint32_t residue)
{
    uint32_t offset = (residue + q - lo % q) % q;
    while (offset % 4)
        offset += q;
    return offset / 4;
}

static void segment(uint32_t lo, uint32_t length, const uint32_t *qs, size_t n)
{
    uint32_t hi = lo + 4 * (length - 1);
    memset(composite, 0, length);
    for (size_t k = 0; k < n && qs[k] * qs[k] <= hi; ++k) {
        uint32_t q = qs[k], i = first_index(lo, q, 0);
        while (lo + 4 * i < q * q)
            i += q;
        for (; i < length; i += q)
            composite[i] = 1;
    }
    for (uint32_t i = 0; i < length; ++i) {
        if (!composite[i]) {
            uint32_t m = (lo - 1) / 2 + 2 * i;
            state[i] = (struct item){m, m, m, 0, 1};
        }
    }
    for (size_t k = 0; k < n && qs[k] * qs[k] <= (hi - 1) / 2; ++k) {
        uint32_t q = qs[k];
        for (uint32_t i = first_index(lo, q, 1); i < length; i += q) {
            if (composite[i])
                continue;
            struct item *s = &state[i];
            do {
                s->remaining /= q;
            } while (s->remaining % q == 0);
            remove_factor(s, lo + 4 * i, q);
        }
    }
    for (uint32_t i = 0; i < length; ++i) {
        if (composite[i])
            continue;
        struct item *s = &state[i];
        uint32_t p = lo + 4 * i;
        if (s->remaining > 1)
            remove_factor(s, p, s->remaining);
        printf("%" PRIu32 "\t%" PRIu32 "\t%" PRIu32 "\t%" PRIu32 "\t%" PRIu32 "\t%" PRIu32 "\n",
               p, s->h3, s->h5, s->top, s->top_pp, max32(s->h3, s->h5));
    }
}

int main(int argc, char **argv)
{
    uint32_t x, lo = 7;
    if (argc < 2 || argc > 3 || !parse_u32(argv[1], 1000000000, &x)
        || (argc == 3 && !parse_u32(argv[2], x, &lo))) {
        fputs("usage: x00p2_periods X [LOW], 0 <= LOW <= X <= 1000000000\n", stderr);
        return 2;
    }
    setvbuf(stdout, output_buffer, _IOFBF, sizeof output_buffer);
    puts("p\th3\th5\ttop\ttop_pp\tH");
    if (lo < 7)
        lo = 7;
    lo += (3 - lo) & 3u;
    uint32_t primes[ROOT / 2];
    size_t n = base_primes(x, primes);
    for (; lo <= x; lo += 4 * SEGMENT) {
        uint32_t length = (x - lo) / 4 + 1;
        segment(lo, length < SEGMENT ? length : SEGMENT, primes, n);
        if (ferror(stdout))
            return 1;
    }
    return fflush(stdout) == EOF;
}
