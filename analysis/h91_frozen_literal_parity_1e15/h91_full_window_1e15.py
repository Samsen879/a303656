"""Exact frozen H91 count. Requires Python 3 and g++ with C++17 and __int128.

Keep this file beside the byte-pinned h91_compressed_odd_shell_union.py.
Use --check-16 to replay the wide CRT count with a different leaf cutoff.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

PIN = "182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2"
NATIVE = r'''
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <string>
#include <vector>
using u64=std::uint64_t;
using i64=std::int64_t;
using u128=__uint128_t;
using i128=__int128_t;
struct Atom { u64 a; i64 c; };
struct Clock {
    u64 n;
    std::vector<Atom> atoms;
};
struct Row {
    u64 p,T;
    std::vector<u64> A,J;
};
struct Block {
    std::vector<Clock> clocks;
};
std::vector<Block> blocks;
std::vector<Row> rows;
std::vector<unsigned> row_start;
std::vector<std::unique_ptr<std::uint16_t[]>> small(65537);
struct Entry { u64 a=0,n=0,inv=0; };
std::vector<Entry> big(1<<19);
u64 expanded=0, probes=0, points=0, masks=0, row_reads=0, misses=0;
u64 limit=64;

u64 mod(i64 x,u64 n) {
    i64 r=x%i64(n);
    return r<0 ? r+n : r;
}
u64 residue_product(u64 x,u64 y,u64 n) {
    return n<=UINT32_MAX ? x*y%n : u128(x)*y%n;
}
u64 egcd(u64 a,u64 n) {
    i128 c=0,d=1;
    u64 m=n;
    while(a) {
        u64 q=m/a,r=m%a;
        i128 w=c-i128(q)*d;
        c=d; d=w; m=a; a=r;
    }
    assert(m==1);
    if(c<0)c+=n;
    assert(c>0 && c<n);
    ++misses;
    return c;
}
u64 inverse(u64 m,u64 n) {
    if(n==1) return 0;
    u64 a=m%n;
    if(n<=65536) {
        if(!small[n]) small[n]=std::make_unique<std::uint16_t[]>(n);
        auto& t=small[n][a];
        if(!t) t=egcd(a,n);
        return t;
    }
    u64 h=(a*0x9e3779b97f4a7c15ULL)^(n*0xbf58476d1ce4e5b9ULL);
    Entry& e=big[(h^(h>>31))&(big.size()-1)];
    if(e.a!=a || e.n!=n)e={a,n,egcd(a,n)};
    return e.inv;
}
u64 phase(u64 a,u64 shift,u64 inv,u64 n) {
    u64 d=a>=shift ? a-shift : a+n-shift;
    return residue_product(d,inv,n);
}
bool pass(unsigned i,i64 k) {
    ++points;
    for(unsigned j=row_start[i];j<rows.size();++j) {
        ++row_reads;
        const auto& r=rows[j];
        u64 a=mod(k,r.T);
        for(unsigned v=0;v<r.A.size();++v) {
            if(a==r.A[v] && mod(k,r.T*r.p)!=r.J[v])return false;
        }
    }
    return true;
}
u64 mask_count(unsigned i,i64 k,u64 m,u64 h) {
    assert(h<=64);
    ++masks;
    u64 failures=0;
    const u64 full=h==64 ? ~u64(0) : (u64(1)<<h)-1;
    for(unsigned j=row_start[i];j<rows.size();++j) {
        ++row_reads;
        const auto& r=rows[j];
        const u64 v=inverse(m,r.T), s=mod(k,r.T);
        for(unsigned b=0;b<r.A.size();++b) {
            u64 a=phase(r.A[b],s,v,r.T);
            for(;a<h;a+=r.T) {
                const u64 bit=u64(1)<<a;
                if(!(failures&bit) && mod(k+i64(m*a),r.T*r.p)!=r.J[b])
                    failures|=bit;
            }
        }
        if(failures==full)return 0;
    }
    return h-__builtin_popcountll(failures);
}
u64 visit(unsigned i,i64 k,u64 m,u64 h) {
    if(i==blocks.size())return h;
    if(h==1)return pass(i,k);
    if(h<=limit)return mask_count(i,k,m,h);
    ++expanded;
    i128 count=h;
    for(unsigned j=i;j<blocks.size();++j) {
        for(const auto& q: blocks[j].clocks) {
            u64 n=q.n,v=inverse(m,n),s=mod(k,n);
            probes+=q.atoms.size();
            for(const auto& t:q.atoms) {
                u64 offset=phase(t.a,s,v,n);
                if(offset>=h)continue;
                u64 entries=(h-1-offset)/n+1;
                i64 first=k+i64(m*offset);
                u64 passes;
                if(entries==1)passes=pass(j+1,first);
                else {
                    assert(u128(m)*n<=UINT64_MAX);
                    passes=visit(j+1,first,m*n,entries);
                }
                count-=i128(t.c)*passes;
            }
        }
    }
    assert(count>=0 && count<=h);
    return (u64)count;
}
int main(int argc,char** argv) {
    if(argc>1)limit=std::strtoul(argv[1],nullptr,10);
    assert(limit>=1 && limit<=64);
    i64 lo,hi; unsigned total;
    std::cin>>lo>>hi>>total;
    assert(lo<=hi && i128(hi)-lo<std::int64_t(INT64_MAX));
    blocks.resize(total);
    for(auto& block:blocks) {
        row_start.push_back(rows.size());
        std::string ignored;
        unsigned na,nr;
        std::cin>>ignored>>na>>nr;
        std::map<u64,std::vector<Atom>> by_modulus;
        for(unsigned j=0;j<na;++j) {
            u64 a,n; i64 c;
            std::cin>>a>>n>>c;
            assert(n>0 && n<=INT64_MAX && a<n);
            by_modulus[n].push_back({a,c});
        }
        for(auto& [n,atoms]:by_modulus)
            block.clocks.push_back({n,std::move(atoms)});
        for(unsigned j=0;j<nr;++j) {
            Row r; unsigned u,v;
            std::cin>>r.p>>r.T>>u>>v;
            assert(u==v && r.T>0 && r.p>0 && u128(r.T)*r.p<INT64_MAX);
            r.A.resize(u); r.J.resize(v);
            for(auto& a:r.A)std::cin>>a;
            for(auto& a:r.J)std::cin>>a;
            for(unsigned k=0;k<u;++k)
                assert(r.A[k]<r.T && r.J[k]<r.p*r.T && r.J[k]%r.T==r.A[k]);
            rows.push_back(std::move(r));
        }
    }
    assert(std::cin);
    row_start.push_back(rows.size());
    auto start=std::chrono::steady_clock::now();
    u64 answer=visit(0,lo,1,u64(hi-lo)+1);
    double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::cout<<answer<<" nodes "<<expanded<<" probes "<<probes<<" singletons "<<points
             <<" masks "<<masks<<" row_reads "<<row_reads<<" inverse_misses "<<misses
             <<" seconds "<<seconds<<"\n";
}
'''

def encode(lo,hi,spec):
    text = [f'{lo} {hi} {len(spec)}']
    for m,atoms,rows in spec:
        text.append(f'{m} {len(atoms)} {len(rows)}')
        text.extend(f'{a} {n} {c}' for a,n,c in atoms)
        for p,T,A,J in rows:
            text.append(' '.join(map(str,(p,T,len(A),len(J),*A,*J))))
    return '\n'.join(text)+'\n'


def loss_from_rows(rows,join):
    product = {(0,1):1}
    for p,T,A,J in rows:
        terms = [(0,1,1)]+[(a,T,-1) for a in A]+[(b,p*T,1) for b in J]
        newer = {}
        for (a,m),c in product.items():
            for b,n,d in terms:
                key = join(a,m,b,n)
                if key is not None:
                    newer[key] = newer.get(key,0)+c*d
        product = {key:c for key,c in newer.items() if c}
    loss = {key:-c for key,c in product.items()}
    loss[0,1] = loss.get((0,1),0)+1
    return [(a,m,c) for (a,m),c in loss.items() if c]


def native_count(exe,lo,hi,spec,leaf=64):
    done = run([str(exe),str(leaf)],input=encode(lo,hi,spec),text=True,
               capture_output=True,check=True)
    return int(done.stdout.split()[0]),done.stdout.strip()


def arithmetic_controls(exe,join):
    zero = [[(3,1,[0],[0])]]
    groups = [
        [(7,10,[2,3],[12,33]), (11,6,[0,3],[12,9])],
        [(13,17,[1,4],[18,55])],
    ]
    for lo,hi,table in ((1,2,zero),(-997,883,groups)):
        spec = [(0,loss_from_rows(row,join),row) for row in table]
        expected = sum(all(k%T not in A or k%(p*T) in J
                           for row in table for p,T,A,J in row)
                       for k in range(lo,hi+1))
        assert native_count(exe,lo,hi,spec,1)[0] == expected
        assert native_count(exe,lo,hi,spec,64)[0] == expected
    print('zero and overlapping signed controls verified')


def main():
    cli = ArgumentParser()
    cli.add_argument('--check-16',action='store_true')
    args = cli.parse_args()
    source = Path(__file__).with_name('h91_compressed_odd_shell_union.py')
    assert sha256(source.read_bytes()).hexdigest()==PIN
    base = run_path(str(source),run_name='h91_frozen_baseline')
    rows = base['active_rows']()
    assert (len(rows),sum(len(J) for T,A,J in rows.values()))==(103,221)
    assert all(p*T < 2*10**12+1 for p,(T,A,J) in rows.items())
    blocks = base['block_tables'](rows,-10**12,10**12)
    spec = []
    for m,den,loss,_ in blocks:
        part = [(p,T,A,J) for p,(T,A,J) in rows.items() if m%(p*T)==0]
        assert den==1 and part
        spec.append((m,loss,part))
    assert len(spec)==92 and sum(len(part) for _,_,part in spec)==103

    with TemporaryDirectory(prefix='h91-phase-cap-') as td:
        cpp,exe = Path(td)/'cap.cpp',Path(td)/'cap'
        cpp.write_text(NATIVE)
        run(['g++','-O3','-std=c++17',str(cpp),'-o',str(exe)],check=True)
        arithmetic_controls(exe,base['join'])
        for h,cap0,odd0,points0,promoted0,exact0 in (
            (10**12,1761212070084,76645,30,23,1761211993416),
            (10**13,17612120685383,767227,44,42,17612119918114),
            (10**15,1761212068883001,76729250,11,3,1761211992153748),
        ):
            lo,hi = -h,h
            shells,pending = base['make_shells'](rows,lo,hi)
            seeds,_,edges = base['union_sources'](shells,lo,hi)
            if h<10**15:
                assert not edges
            else:
                assert (len(shells),len(pending),len(edges))==(225,14,2)
                assert base['check_overlaps'](rows,shells,edges)==1
            settled,_ = base['restricted'](blocks,lo,hi,seeds)
            unresolved,promoted = base['promotion_count'](rows,pending,seeds)
            assert (settled,unresolved,promoted)==(odd0,points0,promoted0)
            cap,log = native_count(exe,lo,hi,spec)
            assert cap==cap0 and cap-settled-promoted==exact0
            print(h,log,flush=True)
            if h==10**15 and args.check_16:
                second,log = native_count(exe,lo,hi,spec,leaf=16)
                assert second==cap
                print('leaf limit 16',log,flush=True)
            print('cap',cap,'settled',settled,'singles',unresolved,
                  'odd singles',promoted,'literal',cap-settled-promoted,flush=True)

if __name__ == '__main__':
    main()
