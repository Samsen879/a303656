// From here: bash code/bonus.sh 49 12 50
// Add signed affine corrections for the number of positive jumps before 101.
vector<pair<int,int>> bonus_list;
int bonus_cut;
constexpr int extra_primes[]={29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
void readbonus(){
    ifstream f("code/receipts/bonus.txt");string tag;
    f>>tag>>bonus_cut;
    check(bool(f)&&tag=="K"&&bonus_cut==5);
    int q,g;
    while(f>>q>>g){
        check(q>=10007&&0<=g&&g<=450&&(bonus_list.empty()||q>bonus_list.back().first));
        bonus_list.emplace_back(q,g);
    }
    check(!bonus_list.empty()&&bonus_list[0].first==10007);
}
int bonus(int p){
    if(tiny)return p>97?100:0; // Synthetic test of both signs inside the short table.
    auto it=upper_bound(bonus_list.begin(),bonus_list.end(),pair{p,451});
    if(it==bonus_list.begin())return 0;
    return prev(it)->second;
}
array<V,vertices> pending;
void jump(const V&,V&,const Group&,U);
void twostates(const Group&g,int hue){
    if(g.lo>97){
        jump(W,H1,g,*max_element(W.begin(),W.end()));
        return;
    }
    // At the point just before g.lo, n opportunities have already passed.
    int n=int(lower_bound(begin(extra_primes),end(extra_primes),g.lo)-begin(extra_primes));
    check(n<16&&extra_primes[n]==g.lo&&g.lo==g.hi);
    if(hue<vertices){
        auto&delay=pending[hue];
        const auto&post=answer[hue+vertices];
        delay.resize(W.size());
        U hi=0;
        for(size_t i=0;i<W.size();i++){
            G[i]=ceilq(n*W[i]+post[i],n+1);
            delay[i]=ceilq(W[i]+n*post[i],n+1);
            hi=max(hi,G[i]);
        }
        jump(G,H1,g,hi);
    }else{
        jump(W,H1,g,*max_element(W.begin(),W.end()));
        W.swap(pending[hue-vertices]);
    }
}
