#include <stdio.h>
void calcul(float *a, float *b, float *somme, float *produit);
int main(void) {
    float a[4] = {1.0f, 2.5f, -3.0f, 4.0f};
    float b[4] = {0.5f, 0.5f, 3.0f, 10.0f};
    float somme[4], produit[4];
    calcul(a, b, somme, produit);
    printf("somme   :");
    for (int i = 0; i < 4; i++) printf(" %.2f", somme[i]);
    printf("\nproduit :");
    for (int i = 0; i < 4; i++) printf(" %.2f", produit[i]);
    printf("\n");
    return 0;
}
