#include <stdio.h>

int main(void) {
    /* deux types pour la meme memoire */
    union { float reel; int entier; } memoire;
    memoire.reel = 1.0f;
    /* on relit les octets d'un float comme un int */
    printf("%d\n", memoire.entier);
    if (memoire.entier = 0)  /* affectation au lieu de == : accepte */
        printf("jamais affiche\n");
    printf("memoire.entier = %d\n", memoire.entier);
    return 0;
}
