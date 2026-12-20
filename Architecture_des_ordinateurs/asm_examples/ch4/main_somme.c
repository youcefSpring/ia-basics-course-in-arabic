#include <stdio.h>
long somme(long a, long b);
int main(void) {
    long resultat = somme(5000000000, 7);
    printf("somme = %ld\n", resultat);
    return 0;
}
