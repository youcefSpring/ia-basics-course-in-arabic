#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int achats = 0;   // nombre d'achats
    srand(1);         // graine fixe : même résultat à chaque fois
    for (int n = 1; n <= 1000000; n++) {
        double u = rand() / (RAND_MAX + 1.0);   // nombre au hasard dans [0,1[
        if (u < 0.2) achats++;                  // vrai avec la probabilité 0,2
        if (n == 10 || n == 100 || n == 10000 || n == 1000000)
            printf("n = %7d   f = %.4f\n", n, (double)achats / n);
    }
    return 0;
}
