// Standalone second decision on an adjacency matrix. No search-engine libraries.
// g++ -O3 -march=native -std=c++17 -fopenmp independent.cpp -o independent
#include <algorithm>
#include <atomic>
#include <bitset>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#include <omp.h>
#ifdef NDEBUG
#error "Validation must stay enabled"
#endif
using namespace std;
using Bits = __uint128_t;
constexpr int N = 512;
using Set = bitset<N>;
int n, b, target, minimum_size, limit;
Set edge[N], outside;
int move_to_zero[N][N];
Bits inside[N];
atomic<bool> found{false};

int low(Bits x) {
    return uint64_t(x) ? __builtin_ctzll(x) : 64 + __builtin_ctzll(x >> 64);
}
int high(Bits x) {
    return uint64_t(x >> 64) ? 127 - __builtin_clzll(x >> 64) : 63 - __builtin_clzll(x);
}
int size128(Bits x) {
    return __builtin_popcountll(x) + __builtin_popcountll(x >> 64);
}

// Every vertex maps its block bijectively onto the first block. On that
// block we can apply any of its normalizing maps again after the initial move.
void validate() {
    Set all;
    for (int i=0; i<n; ++i) all.set(i);
    Set first;
    for (int i=0; i<b; ++i) first.set(i);
    outside = all ^ first;
    Set block[N];
    for (int v=0; v<n; ++v) {
        Set image;
        assert(!edge[v][v] && move_to_zero[v][v] == 0);
        for (int u=0; u<n; ++u) {
            int y=move_to_zero[v][u];
            assert(y>=0 && y<n);
            image.set(y);
            if (y<b) block[v].set(u);
            assert(edge[v][u] == edge[u][v]);
            if (edge[v][u]) assert((edge[v] & edge[u]).none());
            if (v<b && u<b && edge[v][u]) inside[v] |= Bits(1)<<u;
        }
        assert(image == all && (v>=b || block[v]==first));
    }
    for (int v=0; v<n; ++v) {
        auto p=move_to_zero[v];
        for (int u=0; u<n; ++u) {
            assert(block[v][u] ? block[v]==block[u] : (block[v]&block[u]).none());
            for (int w=0; w<n; ++w) {
                assert(edge[u][w] == edge[p[u]][p[w]]);
                if (p[u]<b) assert(move_to_zero[p[u]][p[w]] == move_to_zero[u][w]);
            }
        }
    }
}

// A smaller normalized prefix is still smaller when later vertices are added.
bool canonical(Bits chosen) {
    for (Bits piv=chosen; piv; piv&=piv-1) {
        auto perm=move_to_zero[low(piv)];
        Bits translated=0;
        for (Bits y=chosen; y; y&=y-1) translated |= Bits(1)<<perm[low(y)];
        Bits diff=translated^chosen;
        if (diff && (translated & (diff & -diff))) return false;
    }
    return true;
}

struct Prefix { Bits chosen, later; Set avail; };
vector<Prefix> jobs;
struct Decision {
    long long nodes=0, tests=0;
    Bits bad[128];

    // A matching of size p bounds the independence number by |V|-p.
    // If need-1 singles/pairs do not cover V, branch on an uncovered
    // vertex of the desired set. Do not enforce any other block quotas.
    bool branch(Bits free, int need) {
        ++nodes;
        if (need==1) return free!=0;
        int slack=size128(free)-need;
        if (slack<0) return false;
        Bits tail=free;
        for (int i=1; i<need; ++i) {
            if (!tail) return false;
            Bits adj=bad[low(tail)];
            tail &= tail-1;
            Bits other=tail & adj;
            if (other) {
                if (--slack<0) return false;
                tail &= ~(other & -other);
            }
        }
        while (tail) {
            int x=high(tail);
            Bits bit=Bits(1)<<x;
            free &= ~bit;
            tail &= ~bit;
            if (branch(free & ~bad[x], need-1)) return true;
        }
        return false;
    }

    bool complete(Set pool,int need) {
        ++nodes;
        if (need==0) return true;
        int count=pool.count();
        if (count<need) return false;
        // For large sets branch on the highest-degree vertex directly.
        if (count>128) {
            int best=-1, score=-1;
            for (int x=pool._Find_first(); x<n; x=pool._Find_next(x)) {
                int d=(pool&edge[x]).count();
                if (d>score) {best=x; score=d;}
            }
            pool.reset(best);
            return complete(pool & ~edge[best],need-1) || complete(pool,need);
        }
        int list[128], position[N], order[128], m=0;
        for (int v=pool._Find_first(); v<n; v=pool._Find_next(v)) {
            int d=(pool & edge[v]).count(), j=m++;
            while (j && order[j-1]>d) {
                list[j]=list[j-1]; order[j]=order[j-1]; --j;
            }
            list[j]=v; order[j]=d;
        }
        for (int i=0; i<m; ++i) position[list[i]]=i;
        for (int i=0; i<m; ++i) {
            Set conflicts=edge[list[i]] & pool;
            Bits mask=0;
            for (int y=conflicts._Find_first(); y<n; y=conflicts._Find_next(y))
                mask |= Bits(1)<<position[y];
            bad[i]=mask;
        }
        return branch(~Bits(0)>>(128-m),need);
    }

    void visit(Prefix state, bool split) {
        if (found.load(memory_order_relaxed)) return;
        int s=size128(state.chosen);
        if (split && s==min(5,minimum_size)) {
            jobs.push_back(state);
            return;
        }
        if (s>=minimum_size) {
            ++tests;
            Set pool=state.avail & outside;
            if (s==limit) {
                for (Bits x=state.later; x; x&=x-1) pool.set(low(x));
            }
            if (complete(pool,target-s)) {found=true;return;}
            if (s==limit) return;
        }
        while (state.later) {
            int v=low(state.later);
            state.later &= state.later-1;
            Bits picked=state.chosen | (Bits(1)<<v);
            if (canonical(picked))
                visit({picked,state.later & ~inside[v],state.avail & ~edge[v]},split);
        }
    }
};

int main(int argc,char**argv) {
    assert(argc==2 && atoi(argv[1])>=1);
    if (!(cin>>n>>b>>target)) return 2;
    assert(0<n && n<=N && b>0 && b<=128 && n%b==0 && 2<=target && target<=n);
    for (int v=0; v<n; ++v) {
        string line; cin>>line;
        assert(int(line.size())==n && line.find_first_not_of("01")==string::npos);
        for (int u=0; u<n; ++u) edge[v][u]=(line[u]=='1');
    }
    for (int v=0; v<n; ++v) for (int u=0; u<n; ++u)
        if (!(cin>>move_to_zero[v][u])) return 2;
    validate();
    minimum_size=(target+n/b-1)/(n/b);
    limit=min(target,max(minimum_size,10));
    Decision root;
    root.visit({1,(~Bits(0)>>(128-b)) & ~Bits(1) & ~inside[0],outside & ~edge[0]},true);
    long long nodes=0, tests=0, done=0;
    #pragma omp parallel num_threads(atoi(argv[1])) reduction(+:nodes,tests,done)
    {
        Decision local;
        #pragma omp for schedule(dynamic,1)
        for (int i=0; i<int(jobs.size()); ++i) {
            local.visit(jobs[i],false);
            ++done;
        }
        nodes+=local.nodes; tests+=local.tests;
    }
    assert(done==static_cast<long long>(jobs.size()));
    cout<<(found?"FAIL":"PASS")<<" "<<n<<" "<<b<<" "<<target<<" "
        <<done<<" "<<tests+root.tests<<" "<<nodes+root.nodes<<endl;
    return found ? 1 : 0;
}
