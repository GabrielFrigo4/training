#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>

static int solve(void) {
    int64_t n = 0;
    if (scanf("%" SCNd64, &n) != 1) {
        return 1;
    }
    if (printf("%" PRId64 "\n", n) < 0) {
        return 1;
    }
    return 0;
}

int main(void) {
    return solve();
}
