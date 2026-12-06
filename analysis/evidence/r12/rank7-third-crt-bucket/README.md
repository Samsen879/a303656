**第三组 CRT 把字面 \(h=81\) 样本的参数访问量减半，含建表时间约提速 1.40 倍。** 使用模 \(37\) 分桶时，右表只存 **1,969,110 个 32 位条目**，约 7.88 MB，无需展开三组 CRT 的乘积表。已完整检查第一根类的首 \(2^{37}\) 项，以及第二根类的真实尾端 65,537 项，两段均无真解。**\(h=81\) 整层未跑，原 \(C\) 仍是 UNKNOWN。**

| 同一字面窗口 | 每个实际参数的访问次数总计 | 精确平方判定 | 建表 | 扫描 |
|---|---:|---:|---:|---:|
| 两组 CRT | 131,564,525 | 660,097 | 0.130 s | 0.815 s |
| 第三组 \(D=37\) | 67,559,833 | 660,097 | 0.129 s | 0.546 s |
| 第三组 \(D=37\cdot41\) | 34,604,955 | 660,097 | 0.130 s | 1.090 s |

更强的第三组访问更少，却多做约 21 倍的桶区间查询。三种方法在较小的 \(2^{30}\) 窗口内，提交精确平方判定的 **5,083 个参数逐项一致**。

### 分桶的精确公式与全层规模

仍取 \(n=N/441=39929C\)、\(M=5^{162}\)。固定高根 \(r\)，以
\[
A(t)=\frac{n-r^2}{M}-2rt-Mt^2
\]
判定平方。设左、右、第三模数分别为 \(P,Q,D\)，两两互素。固定一个左允许类 \(a\)，写 \(t=a+Pk\)。令 \(s=aP^{-1}\bmod Q\)。在右表提升中，\(k=b+z-s\)，其中 \(b\) 是 \(Q\) 的倍数，\(z\) 来自排序后的右表 \(P^{-1}R_Q\bmod Q\)。

第三门允许类 \(u\in P^{-1}R_D\bmod D\) 对应恰好一个右表桶：
\[
z\equiv u-aP^{-1}-b+s\pmod D.
\]
在该桶内按原闭区间截取 \(z\)。不同第三类对应不同桶，每个 \(t\) 也只有一个左类和一个 \(Q\) 周期，因此枚举无重无漏。以左类编号模分片数切分，收据互斥。仅计数时取桶区间的迭代器差，无需访问其中每个参数。

用 \(D=1517\) 仅计数，两根分别为 **46,601,011,213** 和 **46,601,009,249** 个前缀候选。这是精确计数，未做这些候选的最终平方判定。结合样本耗时，本轮止于有独立对照的有限验收。第二根真实尾端的直接模筛给出 **14** 个前缀候选，两片分别为 **5** 和 **9**，直接逐项开平方与分桶均无真解。同尺度正控及精确端点 \(A(110)=0\) 都恢复了 \(t=110\)。

### 内联复验

保存为 `third81.cpp`，执行 `g++ -O3 -std=c++17 third81.cpp -lgmpxx -lgmp -o third81 && ./third81`。代码只重放上述有限验收和完整区间计数。

```cpp
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <vector>

using U=uint64_t;
using Z=mpz_class;
using V=std::vector<uint32_t>;
using W=std::vector<U>;
using Clock=std::chrono::steady_clock;
static_assert(sizeof(unsigned long)>=8);

Z pw(unsigned b,unsigned e) {
    Z z; mpz_ui_pow_ui(z.get_mpz_t(),b,e); return z;
}
U rem(const Z& a,unsigned m) {return mpz_fdiv_ui(a.get_mpz_t(),m);}
U inv(U a,U m) {
    Z x((unsigned long)a),y((unsigned long)m),z;
    int ok=mpz_invert(z.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t());
    assert(ok); return z.get_ui();
}

struct Arc {
    Z a,l,M;
    U hi;
    Arc(const Z& n,const Z& r,const Z& m):a(n-r*r),l(-2*r),M(m) {
        Z R=sqrt(n),t=(R-r)/M;
        assert(r>0 && r<=R && a%M==0 && mpz_fits_ulong_p(t.get_mpz_t()));
        hi=t.get_ui(); a/=M;
        assert(r+M*hi<=R && r+M*(hi+1)>R);
    }
    Z value(U t) const {return (l-M*(unsigned long)t)*(unsigned long)t+a;}
    std::vector<bool> gate(U q) const {
        std::vector<bool> sq(q),g(q);
        for(U i=0;i<q;++i)sq[i*i%q]=true;
        U x=rem(a,q),y=rem(l,q),z=rem(-M,q);
        for(U i=0;i<q;++i)g[i]=sq[(x+y*i+z*i*i)%q];
        return g;
    }
};

V crt(const Arc& a,const std::vector<unsigned>& qs,U want) {
    V v{0}; U m=1;
    for(U q:qs) {
        auto g=a.gate(q);
        V local,next;
        for(U j=0;j<q;++j)if(g[j])local.push_back(j);
        U u=inv(m%q,q);
        assert(m*q<=UINT32_MAX);
        next.reserve(v.size()*local.size());
        for(U x:v)for(U y:local)next.push_back(x+m*((y+q-x%q)*u%q));
        m*=q; v.swap(next);
    }
    assert(m==want);
    return v;
}

W wheel(const Arc& a,U len,const std::vector<unsigned>& qs) {
    W out(len,~U(0));
    for(U q:qs) {
        auto ok=a.gate(q);
        U p=q==256?4:q;
        assert(len%p==0);
        W tile(p);
        for(U w=0;w<p;++w)for(U j=0;j<64;++j)
            if(ok[(64*w+j)%q])tile[w]|=U(1)<<j;
        for(U w=0;w<len;w+=p)for(U j=0;j<p;++j)out[w+j]&=tile[j];
    }
    return out;
}

struct Result {U visits=0,tests=0; W hits,ids;};

template<unsigned D>
Result run(const Arc& a,U lo,U hi,const char* name,bool count=false,
           U shard=0,U shards=1,bool capture=false) {
    static_assert(D==1 || D==37 || D==1517);
    assert(lo<=hi && hi<=a.hi && shard<shards);
    auto begin=Clock::now();
    constexpr U P=665280,Q=86822723;
    auto left=crt(a,{64,27,5,7,11},P), right=crt(a,{13,17,19,23,29,31},Q);
    auto third=crt(a,D==1?std::vector<unsigned>{}
                       :D==37?std::vector<unsigned>{37}
                             :std::vector<unsigned>{37,41},D);
    U ip=inv(P,Q),id=D==1?0:inv(P,D);
    for(auto& z:right)z=U(z)*ip%Q;
    for(auto& z:third)z=U(z)*id%D;
    std::sort(right.begin(),right.end());

    W ends(D+1);
    for(U z:right)++ends[1+z%D];
    for(U d=0;d<D;++d)ends[d+1]+=ends[d];
    V pool(right.size());
    auto cursor=ends;
    for(U z:right)pool[cursor[z%D]++]=z;
    V().swap(right);

    auto A=wheel(a,40500,{256,81,125}),
         B=D==1?wheel(a,1517,{37,41}):D==37?wheel(a,41,{41}):W{~U(0)},
         C=wheel(a,107113,{43,47,53}), E=wheel(a,3599,{59,61});
    constexpr U blen=D==1?1517:D==37?41:1;
    auto ready=Clock::now();

    U queries=0;
    Result out;
    for(U index=shard;index<left.size();index+=shards) {
        U r=left[index];
        if(r>hi)continue;
        U k0=lo>r?(lo-r+P-1)/P:0,k1=(hi-r)/P;
        if(k0>k1)continue;
        U s=r*ip%Q,L=k0+s,H=k1+s,extra=(r*id%D+D-s%D)%D;
        for(U base=L/Q*Q;base<=H;base+=Q) {
            U first=L>base?L-base:0,last=std::min(Q-1,H-base);
            U shift=(extra+base%D)%D;
            for(U u:third) {
                U d=u>=shift?u-shift:u+D-shift;
                auto l=pool.begin()+ends[d],h=pool.begin()+ends[d+1];
                if(first)l=std::lower_bound(l,h,first);
                if(last!=Q-1)h=std::upper_bound(l,h,last);
                ++queries;
                out.visits+=h-l;
                if(count)continue;
                for(;l!=h;++l) {
                    U t=r+P*(base+U(*l)-s),w=t/64,mask=U(1)<<(t%64);
                    if(!(C[w%107113]&mask) || !(A[w%40500]&mask)
                        || !(E[w%3599]&mask) || !(B[w%blen]&mask))continue;
                    ++out.tests;
                    if(capture)out.ids.push_back(t);
                    Z z=a.value(t);
                    if(mpz_perfect_square_p(z.get_mpz_t()))out.hits.push_back(t);
                }
            }
        }
    }
    std::sort(out.hits.begin(),out.hits.end());
    if(capture)std::sort(out.ids.begin(),out.ids.end());
    auto end=Clock::now();
    std::cout<<name<<" "<<lo<<" "<<hi<<" "<<queries<<" "<<out.visits
             <<" "<<out.tests<<" "<<out.hits.size()<<" "
             <<std::chrono::duration<double>(ready-begin).count()<<" "
             <<std::chrono::duration<double>(end-ready).count()<<std::endl;
    return out;
}

int main() {
    Z N=pw(3,540)+pw(5,270)+7986363-pw(3,113)-pw(5,200);
    assert(N%(441UL*39929)==0);
    Z C=N/(441UL*39929);
    assert(mpz_sizeinbase(C.get_mpz_t(),2)==832);
    Z n=39929*C,M=pw(5,162),r=1,m=5;
    assert(rem(n,5)==1);
    while(m<M) {
        Z z=n-r*r;
        assert(z%m==0);
        r+=m*(3*rem(z/m,5)%5); m*=5;
    }
    Arc a(n,r,M),b(n,M-r,M);
    assert(a.hi==185088219284469ULL && b.hi==185088219284468ULL);

    U hi=(1ULL<<37)-1;
    auto x=run<1>(a,0,hi,"two");
    auto y=run<37>(a,0,hi,"third37");
    auto z=run<1517>(a,0,hi,"third1517");
    assert(x.visits==131564525 && y.visits==67559833 && z.visits==34604955);
    assert(x.tests==660097 && y.tests==x.tests && z.tests==x.tests);
    assert(x.hits.empty() && y.hits.empty() && z.hits.empty());

    hi=(1ULL<<30)-1;
    auto t0=run<1>(a,0,hi,"match2",false,0,1,true);
    auto t1=run<37>(a,0,hi,"match37",false,0,1,true);
    auto t2=run<1517>(a,0,hi,"match1517",false,0,1,true);
    assert(t0.ids.size()==5083 && t0.ids==t1.ids && t1.ids==t2.ids);
    assert(run<1517>(a,0,a.hi,"count0",true).visits==46601011213ULL);
    assert(run<1517>(b,0,b.hi,"count1",true).visits==46601009249ULL);

    U lo=b.hi-65536;
    auto tail=run<1517>(b,lo,b.hi,"tail");
    auto s0=run<1517>(b,lo,b.hi,"tail0",false,0,2);
    auto s1=run<1517>(b,lo,b.hi,"tail1",false,1,2);
    assert(tail.visits==14 && s0.visits==5 && s1.visits==9);
    W direct;
    U local=0;
    const std::vector<unsigned> qs={64,27,5,7,11,13,17,19,23,29,31,37,41};
    std::vector<std::vector<bool>> gates;
    for(auto q:qs)gates.push_back(b.gate(q));
    for(U t=lo;t<=b.hi;++t) {
        bool pass=true;
        for(U i=0;i<qs.size();++i)pass=pass&&gates[i][t%qs[i]];
        local+=pass;
        Z v=b.value(t);
        if(mpz_perfect_square_p(v.get_mpz_t()))direct.push_back(t);
    }
    assert(local==14 && direct.empty() && tail.hits==direct);

    Z X=r+110*M,Y=sqrt(a.value(110));
    if(rem(Y,5)==0)++Y;
    Arc pos(X*X+M*Y*Y,r,M),zero(X*X,r,M);
    assert(rem(Y,5) && zero.hi==110);
    assert(run<37>(pos,109,111,"positive").hits==W{110});
    assert(run<1517>(zero,110,110,"zero").hits==W{110});
}
```