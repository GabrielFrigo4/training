#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

namespace {

int solve() {
    std::int64_t n = 0;
    if (!(std::cin >> n)) {
        return 1;
    }
    std::cout << n << '\n';
    return 0;
}

}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    return solve();
}
