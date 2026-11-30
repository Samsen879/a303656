**稀疏 wheel 在原字面 \(h=82\) 的同输入基准上提速约 1.82 倍，包含建表时间。** 测试范围是 \(r\equiv1\bmod5\) 根类的 \(0\le t<2^{33}\)。原分组扫描与触发列表法都把同样的 **41,393** 项送入精确平方判定，均无真解。只排除了这个窗口，**\(h=82\) 未完成，原 \(C\) 仍是 UNKNOWN**。

| 同输入方法 | 访问的 64 位字 | 建表 | 筛与精确判定 | 合计 |
|---|---:|---:|---:|---:|
| 原六组全词扫描 | 134,217,728 | 0.001 s | 0.728 s | 0.730 s |
| 稀疏触发列表 | 69,183,816 | 0.069 s | 0.332 s | 0.401 s |

另行审计触发列表的时间未计入两种扫描。真实平方单点、窗口两端裁剪、\(A(t)=0\) 以及跨周期回绕均有精确正控。

### 可独立核验的跳转表示

在根类 \(x=r+Mt\) 上仍用字面二次式
\[
A(t)=\frac{n-r^2}{M}-2rt-Mt^2,\qquad M=5^{164}.
\]
首轮门取 \(64,27,5,7,11,13,17\)，字周期是 \(P=2,297,295\)。列表只存每周期的非零 `(字偏移, 掩码)`。第 \(k\) 周期直接跳到字 \(kP+\text{偏移}\)，剩余表按**绝对字索引**查相位。首尾用真实 \(t\) 界裁剪。首轮的较浅条件 \(64,27,5\) 之后仍须通过原来的 \(256,81,125\)，所以完整判别条件与基线相同。

字面收据为 **1,184,162 个非零字、1,516,320 个置位**。审计逐位核对每道门，并检查总数等于 CRT 乘积
\[
24\cdot13\cdot3\cdot5\cdot6\cdot6\cdot9=1,516,320.
\]
偏移严格递增，故逐位合法性与基数相等一起证明列表没有漏位或重复。若一个连续窗口横跨 \(T\) 个字，周期内有 \(H\) 个触发字，则访问数至多 \((\lfloor T/P\rfloor+1)H\)。这给出固定 wheel 的可迁移工作量界。固定 \(H/P>0\) 时，扫描仍随窗口长度线性增长。

### 内联复验

保存为 `sparse82.cpp`，执行 `g++ -O3 -std=c++17 sparse82.cpp -lgmpxx -lgmp -o sparse82 && ./sparse82`。扫描行依次输出标签、闭区间端点、访问字数、精确平方判定数、命中数、建表秒数、扫描秒数。

```cpp
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <vector>

using U=uint64_t;
using Z=mpz_class;
using Words=std::vector<U>;
using Clock=std::chrono::steady_clock;
static_assert(sizeof(unsigned long)>=8);

Z power(unsigned a,unsigned e) {
    Z z; mpz_ui_pow_ui(z.get_mpz_t(),a,e); return z;
}
unsigned mod(const Z& z,unsigned q) {
    return mpz_fdiv_ui(z.get_mpz_t(),q);
}

struct Arc {
    Z A,L,M;
    U bound;
    Arc(const Z& n,const Z& r,const Z& m,U hi)
        : A(n-r*r),L(-2*r),M(m),bound(hi) {
        Z last=r+M*hi;
        assert(r>0 && A%M==0 && last*last<=n);
        A/=M;
    }
    std::vector<bool> allowed(unsigned q) const {
        std::vector<bool> squares(q),ok(q);
        for(unsigned i=0;i<q;++i) squares[U(i)*i%q]=true;
        U a=mod(A,q),b=mod(L,q),c=mod(-M,q);
        for(unsigned i=0;i<q;++i) ok[i]=squares[(a+b*i+c*i*i)%q];
        return ok;
    }
    Z value(unsigned long t) const { return (L-M*t)*t+A; }
};

Words wheel(const Arc& a,const std::vector<unsigned>& qs) {
    U P=1;
    for(auto q:qs) P=std::lcm(P,U(q/std::gcd(q,64u)));
    Words out(P,~U(0));
    for(auto q:qs) {
        auto ok=a.allowed(q);
        U p=q/std::gcd(q,64u);
        Words tile(p);
        for(U w=0;w<p;++w)
            for(unsigned j=0;j<64;++j)
                if(ok[(64*w+j)%q]) tile[w]|=U(1)<<j;
        for(U w=0;w<P;w+=p)
            for(U j=0;j<p;++j) out[w+j]&=tile[j];
    }
    return out;
}

const std::vector<unsigned> prefix={64,27,5,7,11,13,17};
constexpr U P=2297295;

struct Trigger {
    std::vector<uint32_t> offsets;
    Words masks;
    explicit Trigger(const Words& w) {
        assert(w.size()==P);
        for(U i=0;i<P;++i)
            if(w[i]) { offsets.push_back(i); masks.push_back(w[i]); }
    }
    void audit(const Arc& a) const {
        U want=1,seen=0,prod=1;
        std::vector<std::vector<bool>> local;
        for(auto q:prefix) {
            assert(std::gcd(prod,U(q))==1);
            prod*=q;
            local.push_back(a.allowed(q));
            want*=std::count(local.back().begin(),local.back().end(),true);
        }
        assert(64*P==prod);
        for(U i=0;i<offsets.size();++i) {
            assert(offsets[i]<P && masks[i] && (!i || offsets[i-1]<offsets[i]));
            for(U mask=masks[i];mask;mask&=mask-1) {
                U t=64*offsets[i]+__builtin_ctzll(mask);
                for(unsigned j=0;j<prefix.size();++j)
                    assert(local[j][t%prefix[j]]);
                ++seen;
            }
        }
        assert(seen==want && seen==1516320 && offsets.size()==1184162);
        std::cout<<"receipt "<<P<<" "<<offsets.size()<<" "<<seen<<"\n";
    }
};

std::vector<U> run(const Arc& a,U lo,U hi,bool sparse,const char* name) {
    auto start=Clock::now(),setup=start;
    assert(lo<=hi && hi<=a.bound);
    U first=lo/64,last=hi/64,checked=0,visited=0;
    std::vector<U> hits;
    auto finish=[&](U w,U mask) {
        if(w==first) mask&=~U(0)<<(lo%64);
        if(w==last)  mask&=~U(0)>>(63-hi%64);
        while(mask) {
            unsigned long t=64*w+__builtin_ctzll(mask);
            mask&=mask-1;
            ++checked;
            Z v=a.value(t);
            if(mpz_perfect_square_p(v.get_mpz_t())) hits.push_back(t);
        }
    };

    auto A=wheel(a,{256,81,125});
    if(!sparse) {
        auto B=wheel(a,{13,17,19,23}), C=wheel(a,{7,11}),
             D=wheel(a,{29,31,37}), E=wheel(a,{41,43,47}),
             F=wheel(a,{53,59,61});
        setup=Clock::now();
        visited=last-first+1;
        for(U w=first;w<=last;++w)
            finish(w,A[w%40500]&B[w%96577]&C[w%77]&D[w%33263]
                     &E[w%82861]&F[w%190747]);
    } else {
        Trigger live(wheel(a,prefix));
        auto B=wheel(a,{19,23,29}), C=wheel(a,{31,37,41}),
             D=wheel(a,{43,47,53}), E=wheel(a,{59,61});
        assert(A.size()==40500 && B.size()==12673 && C.size()==47027
               && D.size()==107113 && E.size()==3599);
        setup=Clock::now();
        for(U base=first/P*P;base<=last;base+=P) {
            auto begin=std::lower_bound(live.offsets.begin(),live.offsets.end(),
                                         first>base ? first-base : 0)
                       -live.offsets.begin();
            auto end=std::upper_bound(live.offsets.begin(),live.offsets.end(),
                                       last-base)-live.offsets.begin();
            visited+=end-begin;
            for(auto j=begin;j<end;++j) {
                U w=base+live.offsets[j];
                U mask=live.masks[j]&B[w%12673];
                if(!mask || !(mask&=A[w%40500]) || !(mask&=C[w%47027])
                         || !(mask&=D[w%107113]) || !(mask&=E[w%3599]))
                    continue;
                finish(w,mask);
            }
        }
    }
    auto end=Clock::now();
    std::cout<<name<<" "<<lo<<" "<<hi<<" "<<visited<<" "<<checked<<" "
             <<hits.size()<<" "<<std::chrono::duration<double>(setup-start).count()
             <<" "<<std::chrono::duration<double>(end-setup).count()<<"\n";
    return hits;
}

int main() {
    Z N=power(3,540)+power(5,270)+7986363-power(3,113)-power(5,200);
    assert(N%(441UL*39929)==0);
    Z C=N/(441UL*39929);
    assert(mpz_sizeinbase(C.get_mpz_t(),2)==832);
    Z n=39929*C,M=power(5,164),r=1,m=5;
    assert(mod(n,5)==1);
    while(m<M) {
        Z u=n-r*r;
        assert(u%m==0);
        r+=m*(3*mod(u/m,5)%5);
        m*=5;
    }
    assert((n-r*r)%M==0);

    U hi=(1ULL<<33)-1;
    Arc literal(n,r,M,hi);
    Trigger(wheel(literal,prefix)).audit(literal);
    auto dense=run(literal,0,hi,false,"dense");
    auto sparse=run(literal,0,hi,true,"sparse");
    assert(dense==sparse && dense.empty());

    // 以下改变 n，保留同尺度和模 M 根类。
    Z x=r+110*M,y=sqrt((n-x*x)/M);
    if(mod(y,5)==0) ++y;
    Z np=x*x+M*y*y;
    assert(np!=n && mod(y,5));
    Arc pos(np,r,M,(1ULL<<22)-1);
    assert(run(pos,0,(1ULL<<22)-1,true,"positive")==std::vector<U>{110});
    assert(run(pos,109,111,true,"clipped")==std::vector<U>{110});
    Arc zero(x*x,r,M,110);
    assert(run(zero,110,110,true,"zero")==std::vector<U>{110});

    const unsigned long t=64UL*P;
    x=r+M*t;
    y=sqrt((n-x*x)/M);
    if(mod(y,5)==0) ++y;
    Arc rollover(x*x+M*y*y,r,M,t+1);
    assert(rollover.value(t)==y*y);
    assert(run(rollover,t-1,t+1,true,"rollover")==std::vector<U>{t});
}
```