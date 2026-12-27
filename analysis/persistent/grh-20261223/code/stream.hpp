// Streaming merge. Replay via bash code/profile.sh 8.
#pragma once
#include "packed.hpp"
#include <memory>
#include <queue>
namespace packed{
struct Blocks {
    std::vector<std::unique_ptr<Reader>> parts;
    Word limit;
    Blocks(int n,std::string prefix=".work/p",int first=0){
        chk(0<=first&&first<n&&n<=(1<<(maxbits-31)));
        for(int i=first;i<n;i++){
#ifdef BRIDGE_FUSED
            parts.emplace_back(new Reader(path(i<256?".work/p":prefix,i)));
#else
            parts.emplace_back(new Reader(path(prefix,i)));
#endif
            const auto &h=parts.back()->head;
            chk(h.lo==border(i)&&h.hi==border(i+1));
        }
        limit=border(n);
    }
    template <class F> Word range(int s,int last,F fn) {
        chk(0<=s&&s<last&&last<=count);
        Word total=0;
        using Key=std::pair<Word,size_t>;
        std::vector<Entry> heads(parts.size());
        for(;s<last;s++){
            std::priority_queue<Key,std::vector<Key>,std::greater<Key>> pq;
            for(size_t i=0;i<parts.size();i++){
                auto &r=*parts[i];r.start(s);
                if(r.left){heads[i]=r.next();pq.push({heads[i].q,i});}
            }
            Entry prev{0,0,0,0};
            while(!pq.empty()){
                auto [q,i]=pq.top();pq.pop();
                auto &r=*parts[i];
                while(true){
                    const auto &d=heads[i];chk(prev<d);prev=d;total++;
                    fn(s,d);
                    if(!r.left)break;
                    heads[i]=r.next();
                    if(heads[i].q!=q){pq.push({heads[i].q,i});break;}
                }
            }
        }
        return total;
    }
};
}
