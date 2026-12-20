#include <stdio.h>
void addition8(float *a, float *b, float *r);
int main(void) {
    float a[8] = {1, 2, 3, 4, 5, 6, 7, 8};
    float b[8] = {10, 10, 10, 10, 10, 10, 10, 10};
    float r[8];
    addition8(a, b, r);
    for (int i = 0; i < 8; i++)
        printf("%.0f ", r[i]);
    printf("\n");
    return 0;
}
