#include <stdio.h>

int depth = 0;

int fib(int rank) {
    for (int level = 0; level < depth; level++) printf("  ");
    printf("fib(%d)\n", rank);
    if (rank < 2) return rank;
    depth++;
    int result = fib(rank - 1) + fib(rank - 2);
    depth--;
    return result;
}

int main(void) {
    printf("= %d\n", fib(4));
    return 0;
}
