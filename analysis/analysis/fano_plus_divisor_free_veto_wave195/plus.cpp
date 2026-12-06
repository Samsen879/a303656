#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using U = __uint128_t;
using L = uint64_t;

std::string decimal(U x) {
    if (!x) return "0";
    std::string s;
    while (x) {
        s.push_back('0' + x % 10);
        x /= 10;
    }
    std::reverse(s.begin(), s.end());
    return s;
}

int main() {
    int p, g, h, b, n;
    if (!(std::cin >> p >> g >> h >> b >> n)) return 1;
    int m = (p - 1) / 2;
    std::vector<int> value(m), idx(p, -1);
    for (int i = 0, w = 1; i < m; ++i) {
        if (idx[w] >= 0) return 2;
        idx[w] = i;
        value[i] = w;
        w = L(w) * g % p;
    }

    std::vector<U> cur(m), next(m);
    cur[0] = 1;
    for (int i = 0; i < n; ++i) {
        int q, e;
        std::cin >> q >> e;
        int a = idx[L(q) * q % p];
        if (a < 0) return 3;
        next = cur;
        for (int j = 1, k = a; j <= e; ++j, k = (k + a) % m) {
            for (int z = 0; z < m-k; ++z) next[z+k] += cur[z];
            for (int z = m-k; z < m; ++z) next[z+k-m] += cur[z];
        }
        cur.swap(next);
    }

    int step = idx[9], cycles = std::gcd(step, m), period = m / cycles;
    int window = 22611, rem = window % period;
    U counts[2][4] = {}, critical[2] = {};
    auto classify = [&](int x) {
        int pp = (52+p-x)%p, nn = (2*p-52-x)%p;
        return int(pp==0 || idx[pp]>=0) + 2*int(nn==0 || idx[nn]>=0);
    };
    for (int start = 0; start < cycles; ++start) {
        U cycle = 0, extra = 0;
        for (int j = 0, z = start; j < period; ++j, z = (z+step)%m) {
            cycle += cur[z];
            if (j==0 || j>period-rem) extra += cur[z];
        }
        int enter = (start+step)%m;
        int leave = (start+L(m-rem+1)*step)%m;
        for (int j = 0, z = start; j < period; ++j, z = (z+step)%m) {
            U weight = cycle*(window/period) + (rem ? extra : 0);
            int x0 = value[(h+z)%m], x1 = value[(b+m-z)%m];
            counts[0][classify(x0)] += weight;
            counts[1][classify(x1)] += weight;
            if (x0==52 || x0==p-52) critical[0] += weight;
            if (x1==52 || x1==p-52) critical[1] += weight;
            if (rem) {
                extra += cur[enter];
                extra -= cur[leave];
            }
            enter = (enter+step)%m;
            leave = (leave+step)%m;
        }
    }
    for (int i = 0; i < 2; ++i) {
        for (U v : counts[i]) std::cout << decimal(v) << ' ';
        std::cout << decimal(critical[i]) << '\n';
    }
}