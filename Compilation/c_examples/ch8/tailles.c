#include <stdio.h>

struct Etudiant {
    char nom[20];
    int  age;
    float moyenne;
};

int suivant(int x) { return x + 1; }

int main(void) {
    int    tableau[10];
    int   *pointeur = tableau;
    int  (*ptr_suivant)(int) = suivant;  /* pointeur vers fonction int -> int */
    printf("char      : %zu octet\n", sizeof(char));
    printf("int       : %zu octets\n", sizeof(int));
    printf("double    : %zu octets\n", sizeof(double));
    printf("int[10]   : %zu octets\n", sizeof(tableau));
    printf("int*      : %zu octets\n", sizeof(pointeur));
    printf("Etudiant  : %zu octets\n", sizeof(struct Etudiant));
    printf("suivant(4): %d\n", ptr_suivant(4));
    return 0;
}
