// Exact arithmetic over possible sizes of a connected nonorthogonality component.
// Standard C++17. Build with c++ -std=c++17 -O3 KD_Below_Two_Verify.cpp -o kd_verify
// Run with ./kd_verify. The note handles the two surviving triples in dimension 3.
#include <algorithm>
#include <array>
#include <cstdint>
#include <tuple>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

using Int = std::int64_t;
static constexpr int max_rank = 511;
struct Audit {
    Int ranges = 0;
    Int individual = 0;
    std::vector<std::tuple<int, Int, Int>> remaining;
};
Int ceil_div(Int x, Int y) { return (x+y-1)/y; } // x>=0 and y>0

// Every n in [low,high] here has the SAME k = ceil(2n/r)-1.
// Upper bounds for the extremal-flat counts use the least support among
// all n in the range, and the largest possible ambient size in trace caps.
int max_plane(int r) { return r == 3 ? 6 : (r >= 7 ? 4 : 5); }

bool rejected(int r, Int k, Int low, Int high, bool refine = false) {
    if (low > r*k - (r-1)*(low/r+1)) return true;
    Int added = k - low/r - 1;
    std::array<Int, max_rank + 1> upper{};
    upper[0] = 0; upper[1] = 1;
    for (int j=2; j<=r; ++j) {
        Int support = std::max(low - (r-j)*added, ceil_div(j*low, r));
        Int cap = std::min(high - (r-j), j<r ? (j*high-1)/r : high);
        if (support > k) {
            cap = std::min(cap, upper[j-1]*support/(support-k));
        }
        if (j==2) cap=std::min<Int>(cap,max_plane(r));
        if (cap < j) return true;
        upper[j] = cap;
    }
    if (upper[r] < low) return true;
    if (refine) {
        // Called only at an individual n. With count lines in an extremal
        // j-flat and a lines in its orthogonal complement, every line
        // outside the complement hits at least delta=H_j-H_(j-1) of
        // those lines. A ray outside the flat and its complement hits
        // itself, >=delta lines from the flat, and >=a-H_(r-j-1)
        // from its complement. Replace H_(j-1) by its known upper bound.
        if (low != high) throw std::logic_error("individual-size refinement");
        for (int j=1; j<r; ++j) {
            Int largest=0;
            for (Int count=j; count<=upper[j]; ++count) {
                Int delta=std::max<Int>(1, count-upper[j-1]);
                Int a=std::max<Int>(0, low-count*k/delta);
                if (a<=upper[r-j] && 1+delta+a<=k+upper[r-j-1]) largest=count;
            }
            if (!largest) return true;
            upper[j]=largest;
        }
    }
    // A greedy extension increases span rank by one. Given 'survive'
    // common perpendicular rays, averaging over next rays outside the
    // current j-span gives the lower bound below. Exact integer rounding
    // applies at every step, because the chosen survivor count is integer.
    Int survive=low;
    for (int j=0;j<r;++j) {
        Int denominator=low-upper[j];
        if (denominator<=k || survive==0) break;
        survive=ceil_div(survive*(denominator-k),denominator);
        if (survive>upper[r-j-1]) return true;
    }
    return false;
}

void check_interval(int r, Int k, Int low, Int high, Audit& audit) {
    if (low>high) return;
    ++audit.ranges;
    if (rejected(r,k,low,high)) return;
    if (low<high) {
        Int middle=(low+high)/2;
        check_interval(r,k,low,middle,audit);
        check_interval(r,k,middle+1,high,audit);
        return;
    }
    ++audit.individual;
    if (low*(k-1)%2) return; // regular graph has an even degree sum
    if (rejected(r,k,low,high,true)) return;
    audit.remaining.emplace_back(r, low, k);
}

int main() {
    constexpr int first = 3, last = max_rank;
    Audit audit;
    for(int r=first;r<=last;++r){
        Int max_n=Int(max_plane(r))*r*(r-1)/2 - 1; // n < binom(r,2)*h_2
        Int last_k=(2*max_n-1)/r;
        for(Int k=1;k<=last_k;++k) {
            Int low=std::max<Int>(r+1,(r*k)/2+1);
            Int high=std::min<Int>(max_n,r*(k+1)/2);
            check_interval(r,k,low,high,audit);
        }
    }
    std::cout<<"ranks "<<first<<".."<<last<<", intervals "<<audit.ranges
             <<", singleton checks "<<audit.individual<<", remaining "<<audit.remaining.size()<<'\n';
    for (auto [r,n,k] : audit.remaining) std::cout << r << " " << n << " " << k << '\n';
    const std::vector<std::tuple<int, Int, Int>> expected{{3, 5, 3}, {3, 8, 5}};
    return audit.remaining == expected ? 0 : 1;
}
