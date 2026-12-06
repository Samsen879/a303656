**原 rank‑7 \(N\) 的 \(h=85\) 和 \(h=84\) 两层均已完整排除。** 对原式 \(N=441\cdot39929\cdot C\)，不存在任一坐标被 \(5^{84}\) 整除的整数两平方表示。两层都覆盖了两条高根类和各自的完整实数界。其余表示尚未判定，**\(C\) 仍是 UNKNOWN**。

### 精确筛与实测

若 \(N=X^2+Y^2\)，模 \(3,7\) 分别迫使 \(21\mid X,Y\)，故可以在 \(n=N/441=39929C\) 上工作。若归一化后第二坐标被 \(F=5^h\) 整除，第一坐标的绝对值必为 \(r+Mt\)，其中 \(M=F^2\)，\(r\) 是 \(n\bmod M\) 的两条平方根之一。\(n\equiv1\bmod5\)，两条根由模 \(5\) 唯一提升。每条根类只需判定
\[
A(t)=\frac{n-r^2}{M}-2rt-Mt^2,\qquad
0\le t\le\left\lfloor\frac{\lfloor\sqrt n\rfloor-r}{M}\right\rfloor
\]
是否为整数平方。

对每个小模数 \(q\)，预先列出 \(A(t)\bmod q\) 为平方的周期位掩码。筛的主循环每次相交 **64 个参数**的掩码，只把剩余位送入 GMP 的精确整数平方判定。平方余数 \(0\) 和最后一个不足 64 位的区块均已处理。整个过程直接使用原始二次式，无多项式近似或取样误差。

| 字面层 | 两条根类的参数总数 | 精确平方判定次数 | 真解 | 筛与验时间 |
|---|---:|---:|---:|---:|
| \(h=85\) | 947,651,683 | 4,557 | 0 | 0.283 秒 |
| \(h=84\) | 23,691,292,068 | 114,216 | 0 | 7.188 秒 |

同一 \(h=85\) 根类的首 \(2^{22}\) 项上，用**同一程序、同一精确平方后端**比较。仅用 \(81,125\) 时送入精确判定 **768,436** 次，耗时 **0.038 秒**。完整面板送入 **21** 次，耗时 **0.0021 秒**。同尺度正控改变 \(n\) 为 \(x^2+5^{170}y^2\)，保留同一根类并令 \(5\nmid y\)。完整面板留下 13 项，精确判定恰好恢复 \(t=110\)。

### 可迁移的平方判定次数上界

对任一奇素数 \(p\nmid nM\)，\(A\) 的判别式是 \(4n\)，故它在 \(\mathbb F_p\) 上非退化。令 \(z_p\) 为其零点数，\(\chi\) 为二次特征，则通过类数恰为
\[
\frac{p+z_p-\chi(-M)}2\le\frac{p+3}2.
\]
配方后，特征和公式来自 \((u-v)(u+v)=a\ne0\) 恰有 \(p-1\) 个解。对 \(s\) 个这样的素数 \(p\ge7\)，若模数积 \(P\le W\)，CRT 给出任意长度 \(W\) 区间中最多
\[
2W\prod_p\frac{p+3}{2p}\le 2W(5/7)^s
\]
项需要精确平方判定。本次完整面板的实际计数由位掩码复验取得。主循环仍扫过 \(\lceil W/64\rceil\) 个字，**没有声称总运行时间次线性**。

### 内联复验

将下段保存为 `qr.cpp`，执行 `g++ -O3 -std=c++17 qr.cpp -lgmpxx -lgmp -o qr && ./qr`。每行依次输出标签、参数数、精确平方判定数、命中数、秒数。

```cpp
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <vector>

using U = uint64_t;
using Z = mpz_class;
static_assert(sizeof(unsigned long) >= 8);

Z power(unsigned a, unsigned e) {
    Z z;
    mpz_ui_pow_ui(z.get_mpz_t(), a, e);
    return z;
}

unsigned mod(const Z& z, unsigned q) {
    return mpz_fdiv_ui(z.get_mpz_t(), q);
}

struct Gate {
    unsigned pos = 0;
    std::vector<U> words;
    double density;
};

Gate make_gate(const Z& A, const Z& L, const Z& M, unsigned q) {
    std::vector<bool> square(q), allowed(q);
    for (unsigned i=0; i<q; ++i) square[(U(i)*i)%q] = true;
    unsigned a=mod(A,q), b=mod(L,q), c=mod(-M,q), count=0;
    for (unsigned t=0; t<q; ++t) {
        allowed[t] = square[(a+U(t)*b+U(t)*t*c)%q];
        count += allowed[t];
    }
    Gate g{0, std::vector<U>(q), double(count)/q};
    for (unsigned w=0; w<q; ++w)
        for (unsigned j=0; j<64; ++j)
            if (allowed[(64*w+j)%q]) g.words[w] |= U(1)<<j;
    return g;
}

std::vector<U> scan(const Z& n, const Z& M, const Z& r, U W,
                    const std::vector<unsigned>& moduli, const char* label) {
    auto start = std::chrono::steady_clock::now();
    Z A=n-r*r, L=-2*r, last=r+M*(W-1), value;
    assert(A%M==0 && last*last<=n);
    A /= M;

    std::vector<Gate> gates;
    for (unsigned q: moduli) gates.push_back(make_gate(A,L,M,q));
    std::sort(gates.begin(), gates.end(),
              [](auto& x, auto& y){return x.density<y.density;});

    U survivors=0;
    std::vector<U> hits;
    for (U left=0; left<W; left+=64) {
        U mask=~U(0);
        for (auto& g: gates) {
            mask &= g.words[g.pos];
            if (++g.pos==g.words.size()) g.pos=0;
        }
        unsigned len=std::min(U(64), W-left);
        if (len<64) mask &= (U(1)<<len)-1;
        while (mask) {
            auto t=(unsigned long)(left+__builtin_ctzll(mask));
            mask &= mask-1;
            ++survivors;
            value=(L-M*t)*t+A;
            if (mpz_perfect_square_p(value.get_mpz_t())) hits.push_back(t);
        }
    }
    std::cout << label << " " << W << " " << survivors << " "
              << hits.size() << " "
              << std::chrono::duration<double>(
                     std::chrono::steady_clock::now()-start).count()
              << "\n";
    return hits;
}

int main() {
    Z N=power(3,540)+power(5,270)+7986363-power(3,113)-power(5,200);
    assert(N%(441UL*39929)==0);
    Z C=N/(441UL*39929);
    assert(mpz_sizeinbase(C.get_mpz_t(),2)==832);
    Z n=39929*C, M=power(5,170), r=1, m=5;
    assert(mod(n,5)==1);
    while (m<M) {
        Z diff=n-r*r;
        assert(diff%m==0);
        r+=m*(3*mod(diff/m,5)%5);
        m*=5;
    }
    assert((n-r*r)%M==0);
    const std::vector<unsigned> base={81,125},
        panel={256,81,125,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};

    auto a=scan(n,M,r,1<<22,base,"base");
    auto b=scan(n,M,r,1<<22,panel,"panel");
    assert(a.empty() && b.empty());

    Z x=r+110*M, y=sqrt((n-x*x)/M);
    if (mod(y,5)==0) ++y;
    Z positive=x*x+M*y*y;
    assert(positive!=n && mod(y,5));
    auto control=scan(positive,M,r,1<<22,panel,"positive");
    assert(control==std::vector<U>{110});

    Z R=sqrt(n);
    for (int h: {85,84}) {
        if (h==84) { M/=25; r%=M; }
        std::vector<Z> roots={r,M-r};
        for (const Z& root: roots) {
            Z width=(R-root)/M+1;
            assert(mpz_fits_ulong_p(width.get_mpz_t()));
            auto hits=scan(n,M,root,width.get_ui(),panel,
                           h==85 ? "literal85" : "literal84");
            assert(hits.empty());
        }
    }
}
```