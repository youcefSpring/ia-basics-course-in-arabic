#include <stdio.h>

int main(void) {
    int    sept = 7, deux = 2;
    double deux_reel = 2.0;
    char   lettre = 'A';

    printf("sept / deux       = %d\n", sept / deux);  /* int / int */
    printf("sept / deux_reel  = %.2f\n", sept / deux_reel);  /* int converti */
    /* conversion explicite */
    printf("(double)sept/deux = %.2f\n", (double)sept / deux);
    printf("lettre + 1        = %d\n", lettre + 1);  /* char -> int */
    int tronque = 3.99;  /* double -> int */
    printf("tronque           = %d\n", tronque);
    return 0;
}
