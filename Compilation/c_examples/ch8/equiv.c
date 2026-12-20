#include <stdio.h>

typedef int Entier;  /* simple synonyme de int */
typedef int *PtrEntier;

int main(void) {
    Entier    age = 10;
    int       copie = age;        /* accepte : Entier et int, meme type */
    PtrEntier ptr_copie = &copie;
    int      *ptr_int = ptr_copie;  /* accepte : meme type int*         */
    printf("%d %d\n", copie, *ptr_int);
    return 0;
}
