#include <stdio.h>
long sum(long a, long b);
int main(void) {
    long result = sum(5000000000, 7);
    printf("sum = %ld\n", result);
    return 0;
}
