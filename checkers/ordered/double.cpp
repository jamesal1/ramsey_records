// Relaxed inner order at every repeated point, permitting either order of the i labels.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <set>
#include <vector>
using namespace std;
using U=unsigned long long;
int b(int x){return x/18;}
int i(int x){return x/6%3;}
int c(int x){return x/3%2;}
int j(int x){return x%3;}
bool intra(int x,int y){
 if(b(x)!=b(y))return true;
 if(i(x)==i(y))return c(x)!=c(y);
 return c(x)==c(y)&&j(x)!=j(y);
}
bool match(int x,int y){
 return (b(x)==b(y)&&(i(x)+1)%3==i(y))||(c(x)==c(y)&&(j(x)+1)%3==j(y));
}
U B[36],D[10],word[10];
vector<U> mask[3];
int degree[10],sz[10],A[10];
long long nodes[11];
bool legal(int v,int d,int w) {
 int degree0=0;
 for(int x=d;x;x&=x-1){
  int u=__builtin_ctz(x);
  degree0+=sz[u];
  if(degree0>4||degree[u]+w>4||(d&A[u]))return false;
 }
 // AC AD BD BE CE with E=v.
 for(int x=d;x;x&=x-1){
  int p=__builtin_ctz(x);
  for(int y=x&(x-1);y;y&=y-1){
   int q=__builtin_ctz(y);
   for(unsigned z=A[p]&(~0u<<(q+1));z;z&=z-1)
    if(A[__builtin_ctz(z)]&A[q]&((1<<p)-1))return false;
  }
 }
 degree[v]=degree0;
 return true;
}
int ind[11][512],weight[11][512],lengths[11];
void dfs(int v,int rem) {
 nodes[rem]++;
 if(!rem) {
    puts("FOUND relaxed K10");
    for(int k=0;k<v;k++)printf("%d %llx %d\n",sz[k],word[k],A[k]);
    exit(1);
 }
 for(int w=min(rem,2);w>=(v?1:2);w--){
   for(U L:mask[w]){
      if(!v && !(L&1))continue;
      int d=0;
      for(int u=0;u<v;u++)if(L&~D[u])d|=1<<u;
      if(!legal(v,d,w))continue;
      int m=0;bool ok=true;
      for(int k=0;k<lengths[v];k++){
         int P=ind[v][k],h=weight[v][k];
         ind[v+1][m]=P;weight[v+1][m++]=h;
         if(P&d)continue;
         if(h+w>4){ok=false;break;}
         ind[v+1][m]=P|(1<<v);weight[v+1][m++]=h+w;
      }
      if(!ok)continue;
      lengths[v+1]=m;
      word[v]=L;sz[v]=w;A[v]=d;D[v]=~0ULL;
      for(U s=L;s;s&=s-1)D[v]&=B[__builtin_ctzll(s)];
      for(int q=d;q;q&=q-1){int t=__builtin_ctz(q);A[t]|=1<<v;degree[t]+=w;}
      dfs(v+1,rem-w);
      for(int q=d;q;q&=q-1){int t=__builtin_ctz(q);A[t]^=1<<v;degree[t]-=w;}
   }
 }
}
int main(){
 for(int x=0;x<36;x++){
    mask[1].push_back(1ULL<<x);
    for(int y=0;y<36;y++){
       if(match(x,y)) B[x]|=1ULL<<y;
       if(x<y&&intra(x,y))mask[2].push_back((1ULL<<x)|(1ULL<<y));
    }
 }
 lengths[0]=1;
 dfs(0,10);
 for(int k=10;k>=0;k--)printf("%d %lld\n",k,nodes[k]);
}
