#include <stdio.h>
#include <math.h>

void test(int k1, int n1, int k2, int n2)   // purchases and visitors of pages A and B
{
    double p1 = (double)k1 / n1, p2 = (double)k2 / n2;
    double p = (double)(k1 + k2) / (n1 + n2);   // common proportion
    double e = sqrt(p * (1 - p) * (1.0 / n1 + 1.0 / n2)); // standard error
    double z = (p2 - p1) / e;
    double vp = erfc(fabs(z) / sqrt(2));   // p-value, two sides
    printf("z = %.2f   p = %.6f   ", z, vp);
    printf(vp < 0.05 ? "reject H0\n" : "keep H0\n");
}

int main(void)
{
    test(80, 400, 120, 500);
    test(800, 4000, 1200, 5000);   // same proportions, 10 times more data
    return 0;
}
