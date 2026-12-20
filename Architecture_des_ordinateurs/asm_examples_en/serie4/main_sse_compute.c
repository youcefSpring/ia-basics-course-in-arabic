#include <stdio.h>
void compute(float *a, float *b, float *sum, float *product);
int main(void) {
    float a[4] = {1.0f, 2.5f, -3.0f, 4.0f};
    float b[4] = {0.5f, 0.5f, 3.0f, 10.0f};
    float sum[4], product[4];
    compute(a, b, sum, product);
    printf("sum     :");
    for (int i = 0; i < 4; i++) printf(" %.2f", sum[i]);
    printf("\nproduct :");
    for (int i = 0; i < 4; i++) printf(" %.2f", product[i]);
    printf("\n");
    return 0;
}
