#include <stdio.h>

int main(void) {
    int    seven = 7, two = 2;
    double two_real = 2.0;
    char   letter = 'A';

    printf("seven / two         = %d\n", seven / two);  /* int / int */
    printf("seven / two_real    = %.2f\n", seven / two_real);  /* int converted */
    /* explicit conversion */
    printf("(double)seven / two = %.2f\n", (double)seven / two);
    printf("letter + 1          = %d\n", letter + 1);  /* char -> int */
    int truncated = 3.99;  /* double -> int */
    printf("truncated           = %d\n", truncated);
    return 0;
}
