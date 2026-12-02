typedef long long Z;
static Z red(Z x,Z m){x%=m;return x<0?x+m:x;}
static void con(const Z *a,const Z *b,int n,int l,Z *c){
  for(int i=0;i<n+l-1;i++)c[i]=0;
  for(int i=0;i<n;i++)for(int j=0;j<l;j++)c[i+j]+=a[i]*b[j];
}
void f(const Z *x,Z m,Z iv,Z iw,int gauge,Z g,Z *out) {
  const Z k[4]={1740,1722,1688,1362};
  const Z a[4]={1,5,25,125}, b[4]={9,81,1,729};
  const Z r[4]={705,-571,-189,55};
  const Z adj[3][3]={{100,-120,20},{-728,648,80},{-18100,-6480,2020}};
  Z y[9], yy[4][17], A[3][17], H[33], C[17], cc[33];
  for(int i=0;i<4;i++){
    y[0]=k[i]%m; for(int j=0;j<8;j++)y[j+1]=red(x[8*i+j],m);
    con(y,y,9,9,yy[i]);
    if(i) yy[i][0]-=a[i]*b[i];
    for(int j=0;j<17;j++) yy[i][j]=red(yy[i][j],m);
  }
  for(int j=1;j<=16;j++){
    Z z=0;for(int i=0;i<4;i++)z+=r[i]*yy[i][j];
    out[j-1]=red(z,m);
  }
  for(int i=0;i<3;i++)for(int j=0;j<=16;j++){
    Z z=0;for(int h=0;h<3;h++)z+=adj[i][h]*yy[h+1][j];
    A[i][j]=red(red(z,m)*iv,m);
  }
  con(A[0],A[1],17,17,H);
  for(int j=0;j<=16;j++)H[j]-=A[2][j];
  C[0]=609%m;
  for(int j=1;j<=16;j++){
    Z z=H[j];for(int i=1;i<j;i++)z-=C[i]*C[j-i];
    C[j]=red(red(z,m)*iw,m);
  }
  con(C,C,17,17,cc);
  for(int j=17;j<=32;j++)out[j-1]=red(H[j]-cc[j],m);
  out[32]=red(x[gauge]-g,m);
}
