// From here: bash code/pairweight.sh 52 4 475 4
// One common decision for all three corner tables in a group.
int depth_pair;
bool selecting=false;
vector<int8_t> policy_pair;
U changes=0,auxsteps=0;
#ifdef CLONEGAP
array<V,colors> kept;
bool is_kept=false,extra_step=false;
const V *other=nullptr;
U selected=0;
#endif
void weightedjump(const V& x,V& out,const Group&g){
    U cf=ceilw(B(g.hi-1)*T,g.hi);
    for(int m=0;m<=M;m++){
        int offset=min(M-m,1)*A;
        for(int i=0;i<L;i++){
            int a=m*A+i*L;
            int r=m*A+min(N,i+g.b)*L;
            for(int j=0;j<L;j++){
                int pos=a+j;
                int left=a+min(N,j+g.b),right=r+j;
                U v=x[left+offset]+x[right+offset];
                auto alt=[&](int f,int e,int h){
                    U a0=x[f],a1=x[f+offset];
                    U t=a0<=a1?a0+((a1-a0+(U(1)<<(h-1))-1)>>(h-1)):a0-((a0-a1)>>(h-1));
                    return t+x[e+min(M-m,h)*A];
                };
#ifdef CLONEGAP
                auto use_both=[&](){
                    check(other&&g.lo>97&&!is_kept);
                    int shift=max(0,g.b-CLONEGAP*u);
                    int row=min(m+1,M)*A+min(N,i+shift)*L+min(N,j+shift);
                    return extra_step?U(0):2*(*other)[row];
                };
#endif
                if(selecting){
                    int h=1;
                    if(i!=j&&m<M){
                        // Both orientations are allowed. Break ties by the
                        // coordinate order so that swapping the marks is exact.
                        int sign=i<j?1:-1;
                        int u=sign>0?left:right,w=sign>0?right:left;
                        for(int k=2;k<=depth_pair;k++){
                            U p=alt(u,w,k),q=alt(w,u,k);
                            if(p<v){v=p;h=sign*k;}
                            if(q<v){v=q;h=-sign*k;}
                        }
                    }
#ifdef CLONEGAP
                    if(other&&use_both()<v){h=0;v=use_both();selected++;}
#endif
                    changes+=h!=1;policy_pair[pos]=h;
                }else{
                    int h=policy_pair[pos];
#ifdef CLONEGAP
                    if(!h)v=use_both();else
#endif
                    if(h!=1)v=h>0?alt(left,right,h):alt(right,left,-h);
                }
                out[pos]+=grouped(cf,v);
            }
        }
    }
}
