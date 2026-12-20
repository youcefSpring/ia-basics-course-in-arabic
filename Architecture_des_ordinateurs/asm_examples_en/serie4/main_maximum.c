#include <stdio.h>
long maximum(long *array, long size);
int main(void) {
    long grades[6] = {12, 15, 9, 18, 6, 14};
    long temperatures[4] = {-7, -2, -12, -5};
    printf("maximum of grades = %ld\n", maximum(grades, 6));
    printf("maximum of temperatures = %ld\n", maximum(temperatures, 4));
    return 0;
}
