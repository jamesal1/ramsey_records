// Independent red check for reversed projection. Count cliques by the
// number of appendix vertices, then search the common core neighbourhood.
// Cases with <3 appendix vertices are checked structurally in reverse_check.py.
#include <cstdint>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
using U=uint64_t;
constexpr int N=3072,W=N/64;
U g[N][W];
int n,b,k,w;
bool clique(U *v,int r,int lo,int hi){
    while(lo<hi && !v[lo])lo++;
    while(hi>lo && !v[hi-1])hi--;
    if(lo==hi || r==1)return lo<hi;
    int count=0;
    for(int j=lo;j<hi;j++)count+=__builtin_popcountll(v[j]);
    if(count<r)return false;
    for(int j=lo;j<hi;j++)while(v[j]){
        int x=64*j+__builtin_ctzll(v[j]);v[j]&=v[j]-1;
        U next[W];
        for(int z=j;z<hi;z++)next[z]=v[z]&g[x][z];
        if(clique(next,r-1,j,hi))return true;
        if(--count<r)return false;
    }
    return false;
}
bool extend(vector<int> const& left,U *core,int r){
    int c=0;
    for(int j=0;j<w;j++)c+=__builtin_popcountll(core[j]);
    if(!c)return false;
    if(r>=3 && c>=k-r){
        U v[W];copy(core,core+w,v);
        if(clique(v,k-r,0,w))return true;
    }
    for(int x:left){
        U next[W];
        for(int j=0;j<w;j++)next[j]=core[j]&g[x][j];
        vector<int> cand;
        for(int y:left)if(y>x && (g[x][y/64]>>(y%64)&1))cand.push_back(y);
        if(extend(cand,next,r+1))return true;
    }
    return false;
}
int main(){
    if(scanf("%d%d%d",&n,&b,&k)!=3 || n+b>N || k<4 || n<=0 || b<=0)return 2;
    w=(n+63)/64;
    for(int i=0;i<n+b;i++){
        char row[N+1];
        if(scanf("%3072s",row)!=1)return 2;
        for(int j=0;j<n+b;j++){
            if(row[j]=='1')g[i][j/64]|=U(1)<<(j%64);
            else if(row[j]!='0')return 2;
        }
    }
    U core[W]{};
    for(int i=0;i<n;i++)core[i/64]|=U(1)<<(i%64);
    vector<int> left;
    for(int i=n;i<n+b;i++)left.push_back(i);
    if(extend(left,core,0))return 1;
    puts("no mixed clique with three or more appendix vertices");
}
