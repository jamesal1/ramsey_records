// Labels (i,j) after forgetting both side coordinates on distinct fibres.
#include <cassert>
#include <cstdio>
int x[10],y[10];
unsigned A[10];
long long C[11];
bool valid(int v,unsigned d){
 for(int i=0;i<v;i++)if((d>>i&1)&&(A[i]&d))return false;
 for(int b=1;b<v;b++)if(d>>b&1)
 for(int c=b+1;c<v;c++)if(d>>c&1)
 for(int k=c+1;k<v;k++)if(A[b]>>k&1)
 if(A[k]&A[c]&((1u<<b)-1))return false;
 return true;
}
void dfs(int v){
 C[v]++;
 if(v==10)return;
 for(x[v]=0;x[v]<3;x[v]++)for(y[v]=0;y[v]<3;y[v]++){
   unsigned d=0;
   for(int u=0;u<v;u++)if((x[u]+1)%3!=x[v]&&(y[u]+1)%3!=y[v])d|=1u<<u;
   if(!valid(v,d))continue;
   A[v]=d;
   for(int i=0;i<v;i++)if(d>>i&1)A[i]|=1u<<v;
   dfs(v+1);
   for(int i=0;i<v;i++)if(d>>i&1)A[i]^=1u<<v;
   A[v]=0;
 }
}
int main(){
 dfs(1);
 for(int i=1;i<=10;i++)printf("%d %lld\n",i,C[i]);
 return C[10]!=0;
}
