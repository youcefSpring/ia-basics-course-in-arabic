#include <stdio.h>
#include <stdlib.h>

int *good(void) {
    int *block = malloc(sizeof(int));
    *block = 42;
    return block;      /* block points into the heap: it survives */
}

int main(void) {
    int *result = good();
    printf("%d\n", *result);
    free(result);
    return 0;
}
