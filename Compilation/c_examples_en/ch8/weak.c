#include <stdio.h>

int main(void) {
    /* two types for the same memory */
    union { float real; int integer; } memory;
    memory.real = 1.0f;
    /* we read the bytes of a float as an int */
    printf("%d\n", memory.integer);
    if (memory.integer = 0)  /* assignment instead of == : accepted */
        printf("never printed\n");
    printf("memory.integer = %d\n", memory.integer);
    return 0;
}
