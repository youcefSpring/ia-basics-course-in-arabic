#include <stdio.h>

int profondeur = 0;

int fib(int rang) {
    for (int niveau = 0; niveau < profondeur; niveau++) printf("  ");
    printf("fib(%d)\n", rang);
    if (rang < 2) return rang;
    profondeur++;
    int resultat = fib(rang - 1) + fib(rang - 2);
    profondeur--;
    return resultat;
}

int main(void) {
    printf("= %d\n", fib(4));
    return 0;
}
