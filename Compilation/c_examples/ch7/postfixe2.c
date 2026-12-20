#include <stdio.h>
#include <ctype.h>

const char *curseur;
void expr(void);

void facteur(void) {
    if (*curseur == '(') { curseur++; expr(); curseur++; }  /* ( expr ) */
    else { putchar(*curseur); curseur++; }                  /* chiffre */
}
void terme(void) {
    facteur();
    while (*curseur == '*' || *curseur == '/') {
        char operateur = *curseur++;
        facteur();
        putchar(operateur);
    }
}
void expr(void) {
    terme();
    while (*curseur == '+' || *curseur == '-') {
        char operateur = *curseur++;
        terme();
        putchar(operateur);
    }
}

int main(void) {
    const char *exemples[] = { "2+3*4", "(2+3)*4", "9-8/2*3" };
    for (int i = 0; i < 3; i++) {
        curseur = exemples[i];
        printf("%-8s -> ", exemples[i]);
        expr();
        printf("\n");
    }
    return 0;
}
