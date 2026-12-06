#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

using U = std::uint64_t;
using W = unsigned __int128;

struct Gate {
    U p, reciprocal;
    std::vector<bool> allowed;
    std::vector<U> residues;

    U residue(U index) const {
        const U quotient=static_cast<U>(static_cast<W>(index)*reciprocal>>64);
        U remainder=index-quotient*p;
        if(remainder>=p) remainder-=p;
        return residues[remainder];
    }
};

struct Receipt {
    std::vector<U> counts;
    std::vector<std::vector<U>> hist;
    std::vector<U> accepted;
    U negative = std::numeric_limits<U>::max();

    bool operator==(const Receipt&) const = default;
};

static U mulmod(U a, U b, U m) {
    return static_cast<U>(static_cast<W>(a)*b % m);
}

static void need(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

static Receipt traverse(U m, const std::vector<U>& left, U q,
                        const std::vector<U>& right, U inverse,
                        U limit, const std::vector<Gate>& gates) {
    need(static_cast<W>(m)*inverse % q==1, "wrong inverse");
    std::vector<U> scaled;
    scaled.reserve(right.size());
    for (U b : right) scaled.push_back(mulmod(b,inverse,q));
    std::sort(scaled.begin(),scaled.end());

    Receipt r;
    r.counts.resize(gates.size()+1);
    for (std::size_t pos=2; pos<gates.size(); ++pos) r.hist.emplace_back(gates[pos].p);
    auto consume = [&](U i) {
        ++r.counts[0];
        for (std::size_t pos=0; pos<gates.size(); ++pos) {
            const auto& g = gates[pos];
            U u = g.residue(i);
            if (pos>=2) ++r.hist[pos-2][u];
            if (!g.allowed[u]) {
                if (pos+1==gates.size() && u!=0) r.negative=std::min(r.negative,i);
                return;
            }
            ++r.counts[pos+1];
        }
        r.accepted.push_back(i);
    };
    for (U a : left) {
        if (a>=limit) continue;
        U top=(limit-1-a)/m;
        need(top<q,"second CRT period");
        U shift=mulmod(a,inverse,q);
        U stop=shift+top+1;
        auto cut=std::lower_bound(scaled.begin(),scaled.end(),shift);
        auto scan = [&](auto first, auto last, U wrap) {
            for (;first!=last;++first) consume(a+m*(*first+wrap-shift));
        };
        if (stop<=q) {
            scan(cut,std::lower_bound(scaled.begin(),scaled.end(),stop),0);
        } else {
            scan(cut,scaled.end(),0);
            scan(scaled.begin(),std::lower_bound(scaled.begin(),scaled.end(),stop-q),q);
        }
    }
    std::sort(r.accepted.begin(),r.accepted.end());
    need(std::adjacent_find(r.accepted.begin(),r.accepted.end())==r.accepted.end(),
         "duplicate survivor");
    return r;
}

static void list(const std::vector<U>& xs) {
    std::cout << '[';
    bool comma=false;
    for (U x:xs) {
        if(comma) std::cout << ',';
        comma=true;
        std::cout << x;
    }
    std::cout << ']';
}

int main() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        U m,q,n,im,iq,nl,nr,ng;
        need(bool(std::cin>>m>>q>>n>>im>>iq>>nl>>nr>>ng),"missing wheel header");
        need(m>1 && q>1 && m<1'000'000'000 && q<1'000'000'000 &&
             n>0 && n<=m*q && nl<=100'000 && nr<=100'000 && ng>=3 && ng<=20,
             "unsupported wheel bounds");
        std::vector<Gate> gates;
        for (U j=0;j<ng;++j) {
            U p,a,d; std::string mask;
            need(bool(std::cin>>p>>a>>d>>mask),"missing gate");
            need(p>1 && p<1024 && a<p && d<p && mask.size()==p,"invalid gate");
            Gate gate{p,static_cast<U>((static_cast<W>(1)<<64)/p),{},{}};
            for(U r=0;r<p;++r) {
                gate.residues.push_back((a+d*r)%p);
            }
            for(char c:mask) {
                need(c=='0'||c=='1',"invalid gate mask");
                gate.allowed.push_back(c=='1');
            }
            gates.push_back(std::move(gate));
        }
        auto residues = [](U size,U mod) {
            std::vector<U> v(size);
            for (U& x:v) need(bool(std::cin>>x) && x<mod,"invalid wheel residue");
            std::sort(v.begin(),v.end());
            need(std::adjacent_find(v.begin(),v.end())==v.end(),"duplicate wheel residue");
            return v;
        };
        auto X=residues(nl,m),Y=residues(nr,q);
        Receipt a=traverse(m,X,q,Y,im,n,gates);
        Receipt b=traverse(q,Y,m,X,iq,n,gates);
        need(a==b,"opposite native traversals disagree");
        std::cout << '[';
        list(a.counts);
        std::cout << ",[";
        for(std::size_t i=0;i<a.hist.size();++i) {
            if(i) std::cout << ',';
            list(a.hist[i]);
        }
        std::cout << "],";
        list(a.accepted);
        std::cout << ',';
        if(a.negative==std::numeric_limits<U>::max()) std::cout << "null";
        else std::cout << a.negative;
        std::cout << "]\n";
    } catch(const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
