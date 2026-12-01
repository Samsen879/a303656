#include <array>
#include <gmpxx.h>
#include <iostream>
#include <utility>
using Z = mpz_class;
using Row = std::array<Z, 4>;

Z weight(const Row& r) {
    Z total = 0;
    for (const auto& x : r) total += abs(x);
    return total;
}

Row reduce(std::array<Row, 4> B, const Z& cutoff) {
    Z D[5] = {1}, A[4][4];
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j <= i; ++j) {
            Z v = 0;
            for (int k = 0; k < 4; ++k) v += B[i][k] * B[j][k];
            for (int k = 0; k < j; ++k)
                v = (D[k+1]*v - A[i][k]*A[j][k]) / D[k];
            if (i == j) D[i+1] = v;
            else A[i][j] = v;
        }
    }
    auto size_reduce = [&](int i, int j) {
        Z num = 2*A[i][j] + D[j+1], den = 2*D[j+1], q;
        mpz_fdiv_q(q.get_mpz_t(), num.get_mpz_t(), den.get_mpz_t());
        if (q == 0) return;
        for (int k = 0; k < 4; ++k) B[i][k] -= q*B[j][k];
        for (int k = 0; k < j; ++k) A[i][k] -= q*A[j][k];
        A[i][j] -= q*D[j+1];
    };
    int i = 1;
    while (i < 4) {
        size_reduce(i, i-1);
        Z f = A[i][i-1];
        if (4*D[i+1]*D[i-1] >= 3*D[i]*D[i] - 4*f*f) {
            for (int j = i-2; j >= 0; --j) size_reduce(i,j);
            if (weight(B[i]) < cutoff) return B[i];
            ++i;
        } else {
            std::swap(B[i], B[i-1]);
            if (weight(B[i-1]) < cutoff) return B[i-1];
            for (int j = 0; j < i-1; ++j)
                std::swap(A[i][j], A[i-1][j]);
            Z d = (D[i-1]*D[i+1] + f*f) / D[i];
            for (int j = i+1; j < 4; ++j) {
                Z a = A[j][i-1], b = A[j][i];
                A[j][i] = (D[i+1]*a - f*b) / D[i];
                A[j][i-1] = (d*b + f*A[j][i]) / D[i+1];
            }
            D[i] = d;
            if (i > 1) --i;
        }
    }
    return B[0];
}

int main() {
    Z N, a, p, S, c;
    if (!(std::cin >> N >> a >> p >> S)) return 1;
    if (!mpz_invert(c.get_mpz_t(), p.get_mpz_t(), N.get_mpz_t())) return 2;
    c = c*a % N;
    std::array<Row, 4> B = {
        Row{N,0,0,0}, Row{c,S,0,0},
        Row{0,c*S,S*S,0}, Row{0,0,c*S*S,S*S*S}
    };
    Row r = reduce(B,a);
    Z power = 1;
    for (const auto& v : r) {
        if (v % power != 0) return 3;
        std::cout << v/power << '\n';
        power *= S;
    }
}
