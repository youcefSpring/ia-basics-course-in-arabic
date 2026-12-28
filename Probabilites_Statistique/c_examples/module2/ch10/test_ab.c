#include <stdio.h>
#include <math.h>

void test(int k1, int n1, int k2, int n2)   // achats et visiteurs des pages A et B
{
    double p1 = (double)k1 / n1, p2 = (double)k2 / n2;
    double p = (double)(k1 + k2) / (n1 + n2);   // proportion commune
    double e = sqrt(p * (1 - p) * (1.0 / n1 + 1.0 / n2)); // erreur type
    double z = (p2 - p1) / e;
    double vp = erfc(fabs(z) / sqrt(2));   // valeur-p, deux côtés
    printf("z = %.2f   p = %.6f   ", z, vp);
    printf(vp < 0.05 ? "rejet de H0\n" : "on garde H0\n");
}

int main(void)
{
    test(80, 400, 120, 500);
    test(800, 4000, 1200, 5000);   // mêmes proportions, 10 fois plus de données
    return 0;
}
