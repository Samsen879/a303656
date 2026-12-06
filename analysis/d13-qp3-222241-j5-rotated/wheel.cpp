// Keep the exact wheel reader and inverse shared with the original engine.
#if defined(__GNUC__)
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#endif
#define main prior_binary_search_entry
#include "../D13_qp3_222241_j6_j7/wheel.cpp"
#undef main
#if defined(__GNUC__)
#pragma GCC diagnostic pop
#endif

struct OrderedClass {
    U z0;
    U base;
};

int main(int argc,char** argv) {
    if (argc!=3) return 2;
    const std::string mode=argv[1], direction=argv[2];
    const bool emit=mode=="emit", reverse=direction=="reverse";
    if ((!emit && mode!="count") || (!reverse && direction!="forward")) return 2;
    try {
        Wheel left=read_wheel(),right=read_wheel();
        if (reverse) std::swap(left,right);
        const U m=left.mod,q=right.mod,iv=inverse(m,q);
        std::vector<OrderedClass> ordered;
        ordered.reserve(left.values.size());
        for (U a:left.values) ordered.push_back({a*iv%q,a});
        std::sort(ordered.begin(),ordered.end(),[](const auto &a,const auto &b){
            return a.z0<b.z0;
        });
        for (auto &r:right.values) r=r*iv%q;
        std::sort(right.values.begin(),right.values.end());
        const auto original_size=right.values.size();
        right.values.reserve(2*original_size);
        for (std::size_t i=0;i<original_size;++i) right.values.push_back(right.values[i]+q);
        const auto &unrolled=right.values;
        U bands;
        if (!(std::cin>>bands) || bands==0 || bands>16) throw std::runtime_error("wrong native band count");
        for (U b=0;b<bands;++b) {
            U state,n,alpha,beta,ng;
            if (!(std::cin>>state>>n>>alpha>>beta>>ng) || n==0 || n>m*q || ng>24)
                throw std::runtime_error("wrong native band span");
            if (reverse) std::swap(alpha,beta);
            if (alpha>=m || beta>=q) throw std::runtime_error("bad native shift");
            std::vector<Gate> gates(ng);
            for (auto &g:gates) {
                if (!(std::cin>>g.p>>g.mask) || g.p<2 || g.p>2000 || g.mask.size()!=g.p ||
                    g.mask.find_first_not_of("01")!=std::string::npos)
                    throw std::runtime_error("wrong translated gate mask");
            }
            const U max_h=(n-1)/m, remainder=(n-1)%m;
            const U band_shift=(beta*iv%q+q-(alpha%q)*iv%q)%q;
            std::vector<U> counts(ng+1),hits;
            for (U carry=0;carry<2;++carry) {
                // The carry is from reducing base-alpha to [0,m).
                if (carry && alpha==0) continue;
                const U shift=(band_shift+carry)%q;
                const auto pivot=std::lower_bound(ordered.begin(),ordered.end(),q-shift,
                    [](const OrderedClass &row,U cut){return row.z0<cut;});
                std::size_t from=0,to=0;
                auto visit=[&](auto first, auto last) {
                    for (auto r=first;r!=last;++r) {
                        if (static_cast<U>(r->base<alpha)!=carry) continue;
                        U a=r->base+(carry?m:0)-alpha;
                        if (a>=n) continue;
                        const U z=(r->z0+shift)%q;
                        const U top=z+max_h;
                        while (from<unrolled.size() && unrolled[from]<z) ++from;
                        while (to<unrolled.size() && unrolled[to]<=top) ++to;
                        std::size_t end=to;
                        // Actual h is max_h or max_h-1. In the second
                        // case there is at most one excluded upper endpoint.
                        if (a>remainder && end>from && unrolled[end-1]==top) --end;
                        counts[0]+=static_cast<U>(end-from);
                        if (!emit) continue;
                        for (auto index=from;index<end;++index) {
                            const U i=a+m*(unrolled[index]-z);
                            if (i>=n) throw std::runtime_error("output escaped native band");
                            U k=0;
                            while (k<ng && gates[k].mask[i%gates[k].p]=='1') ++counts[++k];
                            if (k==ng) hits.push_back(i);
                        }
                    }
                };
                visit(pivot,ordered.end());
                visit(ordered.begin(),pivot);
            }
            std::sort(hits.begin(),hits.end());
            if (std::adjacent_find(hits.begin(),hits.end())!=hits.end())
                throw std::runtime_error("duplicate selected index");
            std::cout<<state;
            for (U c:counts) std::cout<<' '<<c;
            std::cout<<" |";
            for (U h:hits) std::cout<<' '<<h;
            std::cout<<'\n';
        }
    } catch (const std::exception &e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}
