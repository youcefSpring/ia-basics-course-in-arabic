#include <stdio.h>

/* The same symbol + : three different machine operations */
int main(void) {
    int    int_sum = 2 + 3;            /* integer addition */
    double double_sum = 2.5 + 0.25;    /* floating-point addition */
    int    array[5] = {10, 20, 30, 40, 50};
    int   *pointer = array + 3;        /* pointer + integer : address */
    printf("%d %.2f %d\n", int_sum, double_sum, *pointer);
    return 0;
}
