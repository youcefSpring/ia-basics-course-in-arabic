#include <stdio.h>
void addition4(float *a, float *b, float *r);
int main(void) {
    float a[4] = {1.5f, 2.0f, 3.0f, 4.0f};
    float b[4] = {10.0f, 20.0f, 30.0f, 40.0f};
    float r[4];
    addition4(a, b, r);
    for (int i = 0; i < 4; i++)
        printf("%.1f ", r[i]);
    printf("\n");
    return 0;
}
