#include <stdio.h>
long total(long *array, long size);
int main(void) {
    long grades[5] = {12, 15, 9, 18, 6};
    printf("total = %ld\n", total(grades, 5));
    return 0;
}
