#include <stdio.h>

int *bad(void) {
    int local_value = 42;
    return &local_value;     /* disappears at the end of the call! */
}

int main(void) {
    int *pointer = bad();
    printf("%p\n", (void *)pointer);
    return 0;
}
