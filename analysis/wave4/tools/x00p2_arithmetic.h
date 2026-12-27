#ifndef X00P2_ARITHMETIC_H
#define X00P2_ARITHMETIC_H

#include <stdint.h>
#include <stdlib.h>

static inline uint32_t modpow(uint32_t base, uint32_t exponent, uint32_t p)
{
    uint64_t result = 1, power = base % p;
    for (; exponent; exponent >>= 1) {
        if (exponent & 1)
            result = result * power % p;
        power = power * power % p;
    }
    return (uint32_t)result;
}

static inline uint32_t gcd32(uint32_t a, uint32_t b)
{
    while (b) {
        uint32_t remainder = a % b;
        a = b;
        b = remainder;
    }
    return a;
}

static inline uint32_t reduce_order(uint32_t base, uint32_t p, uint32_t order,
                                    uint32_t prime)
{
    while (order % prime == 0 && modpow(base, order / prime, p) == 1)
        order /= prime;
    return order;
}

static inline int parse_u32(const char *source, uint32_t limit, uint32_t *value)
{
    if (!*source)
        return 0;
    uint64_t result = 0;
    for (; *source; ++source) {
        if (*source < '0' || *source > '9')
            return 0;
        result = 10 * result + (unsigned)(*source - '0');
        if (result > limit)
            return 0;
    }
    *value = (uint32_t)result;
    return 1;
}
#endif
