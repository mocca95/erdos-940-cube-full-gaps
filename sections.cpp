// Finite off-diagonal collision and projection counts for slices.md.
// Compile as C++17 with assertions enabled. Inputs are fixed to cap memory.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

using Triple = std::array<int, 3>;
using Edge = std::array<int, 6>;

int form(Triple t) {
    auto cube = [](int x) { return x*x*x; };
    return cube(t[0]) + 2*cube(t[1]) + 4*cube(t[2]);
}

std::vector<Triple> projections(int size) {
    std::vector<Triple> out;
    for (int a=0; a<6; ++a)
        for (int b=a+1; b<6; ++b)
            for (int c=b+1; c<6; ++c) {
                bool whole = (a==0 && c==2) || (a==3 && c==5);
                bool mixed = a%3!=b%3 && b%3!=c%3 && a%3!=c%3;
                if (size==20 || (size==8 && mixed) || (size==2 && whole))
                    out.push_back({a,b,c});
            }
    assert(static_cast<int>(out.size()) == size);
    return out;
}

// At each k, repeatedly remove all edges belonging to a fibre of size < k
// until reaching a fixed point. Only edges surviving k can survive k+1.
void peel(const std::vector<Edge>& edges, int B, int size) {
    auto axes = projections(size);
    std::vector<int> counts(B*B*B), ids(edges.size());
    std::iota(ids.begin(), ids.end(), 0);
    for (int k=2; !ids.empty(); ++k) {
        size_t before;
        do {
            before=ids.size();
            for (const auto& p: axes) {
                auto index = [&](int id) {
                    const auto& e=edges[id];
                    return ((e[p[0]]-1)*B+e[p[1]]-1)*B+e[p[2]]-1;
                };
                for (int i: ids) ++counts[index(i)];
                std::vector<int> retained;
                for (int i: ids)
                    if (counts[index(i)]>=k) retained.push_back(i);
                for (int i: ids) counts[index(i)]=0;
                ids.swap(retained);
                if (ids.empty()) break;
            }
        } while (before!=ids.size() && !ids.empty());
        assert(edges.size()-ids.size() <= std::uint64_t(size)*(k-1)*B*B*B);
        std::cout << "projections " << size << " k " << k
                  << " remaining " << ids.size() << '\n';
    }
}

void experiment(int B) {
    auto decode=[B](int i)->Triple { return {1+i/B/B,1+i/B%B,1+i%B}; };
    std::vector<Edge> edges;
    int support=0, singles=0, total=0, shared=0;
    {
        std::vector<int> first(7*B*B*B+1,-1), next(B*B*B);
        for (int i=0; i<B*B*B; ++i) {
            auto t=decode(i);
            int v=form(t), p=first[v];
            next[i]=p;
            first[v]=i;
            if (p<0) { ++support; ++singles; }
            else if (next[p]<0) --singles;
            auto [x,y,z]=t;
            for (; p>=0; p=next[p]) {
                auto [a,b,c]=decode(p);
                total+=2;
                if (x==a || y==b || z==c) { shared+=2; continue; }
                edges.push_back({x,y,z,a,b,c});
                edges.push_back({a,b,c,x,y,z});
            }
        }
    }
    assert(shared+static_cast<int>(edges.size())==total);
    if (B==10) {
        int direct=0;
        for (int i=0; i<B*B*B; ++i)
            for (int j=0; j<i; ++j)
                if (form(decode(i))==form(decode(j))) direct+=2;
        assert(direct==total);
    }
    std::cout << "B " << B << " support " << support << " singletons " << singles
              << " off_diagonal " << total << " shared " << shared
              << " remaining " << edges.size() << '\n';
    for (int d: {2,4,8,16,32}) {
        int lo=0, hi=0;
        for (const auto& e: edges) {
            int x=std::abs(e[0]-e[3]), y=std::abs(e[1]-e[4]), z=std::abs(e[2]-e[5]);
            lo+=d*std::min({x,y,z})<=B;
            hi+=d*std::max({x,y,z})<=B;
        }
        std::cout << "d " << d << " min<=B/d " << lo << " max<=B/d " << hi << '\n';
    }
    for (int size: {2,8,20}) peel(edges,B,size);
}

int main() {
    assert(form({11,4,1})==form({1,9,1}));
    for (int B: {10,20,40,80,120,160,220}) experiment(B);
}
