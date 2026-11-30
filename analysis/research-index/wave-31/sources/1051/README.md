**原字面 rank‑7 \(N\) 的 \(h=83\) 两条根类已全部排除。** 因此，若 \(N\) 有整数两平方表示，则两个坐标的 \(5\)-赋值都至多为 \(82\)。更低深度尚未判定，**原 \(C\) 仍是 UNKNOWN**。

同输入基准显示，**提速来自预合并周期表**。全零早停确实省掉了后续 AND，但在这个输入上，分支开销略高于省下的工作。

| 实现 | 同一根类首 \(2^{31}\) 项的精确平方判定次数 | 三次实跑中位数 |
|---|---:|---:|
| 18 道逐词相交 | 10,436 | 0.932 秒 |
| 六张预合并表，始终相交 | 10,436 | 0.192 秒 |
| 六张预合并表，全零早停 | 10,436 | 0.203 秒 |

早停版完成了整层，两个进程顺序运行。两条根的余数与闭区间端点另用 Python 整数运算核对。

| 根类 | 完整参数数 | 精确平方判定次数 | 真解 | 壁钟 |
|---|---:|---:|---:|---:|
| \(r\equiv1\bmod5\) | 296,141,150,856 | 1,422,746 | 0 | 28.030 秒 |
| \(r\equiv4\bmod5\) | 296,141,150,855 | 1,421,981 | 0 | 27.650 秒 |

### 可迁移的复杂度结论

对模数 \(q\)，第 \(w\) 个机器字检查 \(t=64w+j\)，故掩码的字周期可取 \(q/\gcd(q,64)\)。一组门的合取可以预存在周期长度为这些字周期最小公倍数的表中。本轮六组长度为 \(40500,96577,77,33263,82861,190747\)，共 **444,025 个 64 位字**。

设第 \(j\) 组有 \(g_j\) 道门、表长 \(L_j\)，窗口有 \(T=\lceil W/64\rceil\) 个字。生成各门后，合表用 \(O(\sum_j g_jL_j)\) 次 AND，表空间为 \(O(\sum_j L_j)\)。始终相交版的筛用 \(O(TG)\) 次字操作，\(G\) 为组数。若前缀相交后有 \(V_j\) 个非零字，逐组早停版只对这 \(V_j\) 个字查询下一组。若该前缀已合为一张周期 \(L\)、每周期有 \(H\) 个非零字的表，则还可以直接遍历这 \(H\) 个偏移，最多访问 \(\lceil T/L\rceil H\) 个字。

这里的工作量界和壁钟结果是两回事。实测基准中，早停版只有 **3,702,858 / 33,554,432** 个字走到第四组，仍略慢于始终相交版。整层结果没有依赖密度估计或计时外推。

### 内联复验

编译后不带参数运行基准与同尺度正控，参数 `0`、`1` 分别重放完整根类。输出列依次为标签、参数数、精确平方判定数、真解数、进入第四组的字数、秒数。

```sh
g++ -O3 -std=c++17 wheel83.cpp -lgmpxx -lgmp -o wheel83
./wheel83
./wheel83 0
./wheel83 1
```

```cpp
#include <cassert>
#include <chrono>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <vector>

using U = uint64_t;
using Z = mpz_class;
using Words = std::vector<U>;
static_assert(sizeof(unsigned long) >= 8);

Z pw(unsigned a, unsigned h) {
    Z z;
    mpz_ui_pow_ui(z.get_mpz_t(), a, h);
    return z;
}
unsigned mod(const Z& z, unsigned q) {
    return mpz_fdiv_ui(z.get_mpz_t(), q);
}

Words gate(const Z& A, const Z& L, const Z& M, unsigned q) {
    std::vector<bool> squares(q), ok(q);
    for (unsigned j=0; j<q; ++j) squares[U(j)*j%q] = true;
    unsigned a=mod(A,q), b=mod(L,q), c=mod(-M,q);
    for (unsigned j=0; j<q; ++j)
        ok[j] = squares[(a+U(b)*j+U(c)*j*j)%q];

    Words result(q/std::gcd(q,64u));
    for (U i=0; i<result.size(); ++i)
        for (unsigned j=0; j<64; ++j)
            if (ok[(64*i+j)%q]) result[i] |= U(1)<<j;
    return result;
}

Words group(const std::vector<Words>& gates, unsigned lo, unsigned hi) {
    U len=1;
    for (unsigned i=lo; i<hi; ++i)
        len=std::lcm(len,U(gates[i].size()));
    Words result(len,~U(0));
    for (unsigned i=lo; i<hi; ++i) {
        const auto& g=gates[i];
        for (U off=0; off<len; off+=g.size())
            for (U j=0; j<g.size(); ++j) result[off+j] &= g[j];
    }
    return result;
}

std::vector<U> scan(const Z& n, const Z& M, const Z& r,
                    U W, int mode, const char* name) {
    auto start=std::chrono::steady_clock::now();
    assert(W && r>0);
    Z A=n-r*r, L=-2*r, z, last=r+M*(W-1);
    assert(A%M==0 && last*last<=n);
    A/=M;

    std::vector<Words> gates;
    for (unsigned q:{256,81,125,13,17,19,23,7,11,29,31,37,41,43,47,53,59,61})
        gates.push_back(gate(A,L,M,q));

    U tests=0, reach=0, words=(W+63)/64;
    std::vector<U> hits;
    auto finish=[&](U w,U mask) {
        U left=64*w;
        if (W-left<64) mask &= (U(1)<<(W-left))-1;
        while (mask) {
            unsigned long t=left+__builtin_ctzll(mask);
            mask &= mask-1;
            ++tests;
            z=(L-M*t)*t+A;
            if (mpz_perfect_square_p(z.get_mpz_t())) hits.push_back(t);
        }
    };

    if (mode) {
        auto a=group(gates,0,3), b=group(gates,3,7), c=group(gates,7,9),
             d=group(gates,9,12), e=group(gates,12,15), f=group(gates,15,18);
        assert(a.size()==40500 && b.size()==96577 && c.size()==77
               && d.size()==33263 && e.size()==82861 && f.size()==190747);
        if (mode==2) {
            for (U w=0; w<words; ++w)
                finish(w,a[w%40500]&b[w%96577]&c[w%77]
                         &d[w%33263]&e[w%82861]&f[w%190747]);
        } else {
            for (U w=0; w<words; ++w) {
                U mask=a[w%40500]&b[w%96577];
                if (!mask || !(mask&=c[w%77])) continue;
                ++reach;
                if (!(mask&=d[w%33263]) || !(mask&=e[w%82861])
                    || !(mask&=f[w%190747])) continue;
                finish(w,mask);
            }
        }
    } else {
        std::vector<U> pos(gates.size());
        for (U w=0; w<words; ++w) {
            U mask=~U(0);
            for (unsigned i=0; i<gates.size(); ++i) {
                mask &= gates[i][pos[i]];
                if (++pos[i]==gates[i].size()) pos[i]=0;
            }
            finish(w,mask);
        }
    }

    std::cout << name << " " << W << " " << tests << " " << hits.size()
              << " " << reach << " "
              << std::chrono::duration<double>(
                     std::chrono::steady_clock::now()-start).count()
              << std::endl;
    return hits;
}

int main(int argc,char** argv) {
    Z N=pw(3,540)+pw(5,270)+7986363-pw(3,113)-pw(5,200);
    assert(N%(441UL*39929)==0);
    Z C=N/(441UL*39929);
    assert(mpz_sizeinbase(C.get_mpz_t(),2)==832);
    Z n=39929*C, M=pw(5,166), r=1, m=5;
    assert(mod(n,5)==1);
    while (m<M) {
        Z v=n-r*r;
        assert(v%m==0);
        r+=m*(3*mod(v/m,5)%5);
        m*=5;
    }
    assert((n-r*r)%M==0);

    if (argc==1) {
        auto a=scan(n,M,r,1ULL<<31,0,"baseline");
        auto b=scan(n,M,r,1ULL<<31,2,"group_all");
        auto c=scan(n,M,r,1ULL<<31,1,"group_early");
        assert(a==b && b==c && a.empty());

        // 改变 n 构造同尺度正控，第二坐标的 5-赋值恰为 83。
        Z x=r+110*M, y=sqrt((n-x*x)/M);
        if (mod(y,5)==0) ++y;
        Z np=x*x+M*y*y;
        assert(np!=n && mod(y,5));
        auto p=scan(np,M,r,1ULL<<22,1,"positive");
        assert(p==std::vector<U>{110});
    } else {
        assert(argc==2 && (argv[1][0]=='0'||argv[1][0]=='1') && !argv[1][1]);
        Z root=argv[1][0]=='0' ? r : Z(M-r);
        Z R=sqrt(n), W=(R-root)/M+1;
        assert(mpz_fits_ulong_p(W.get_mpz_t()));
        assert(root+M*(W-1)<=R && root+M*W>R);
        std::cout << "root " << argv[1] << " " << root << std::endl;
        auto hits=scan(n,M,root,W.get_ui(),1,argv[1]);
        for (U t:hits) std::cout << "hit " << t << "\n";
        assert(hits.empty());
    }
}
```

发布端独立复算两条根类，精确计数全部一致；相同基准仍确认预合并明显更快，但两种预合并方式的快慢反转（0.278 对 0.256 秒的单次复测），因此不应认为早停和全相交的相对性能稳健。详见 `independent-replay.txt`。
