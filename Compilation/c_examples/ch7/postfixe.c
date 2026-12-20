#include <stdio.h>
#include <ctype.h>
#include <stdlib.h>

const char *curseur;

void erreur(void) { printf("\nerreur de syntaxe\n"); exit(1); }

/* terme -> chiffre   { print(chiffre) } */
void terme(void) {
    if (isdigit(*curseur)) { putchar(*curseur); curseur++; }
    else erreur();
}

/* expr -> terme reste
   reste -> + terme { print('+') } reste
          | - terme { print('-') } reste
          | epsilon                          */
void expr(void) {
    terme();
    while (*curseur == '+' || *curseur == '-') {
        char operateur = *curseur;
        curseur++;
        terme();
        putchar(operateur);  /* action semantique APRES le 2e terme */
    }
}

int main(void) {
    const char *exemples[] = { "9-5+2", "1+2+3", "8", "4-1-1" };
    for (int i = 0; i < 4; i++) {
        curseur = exemples[i];
        printf("%-7s -> ", exemples[i]);
        expr();
        if (*curseur != '\0') erreur();
        printf("\n");
    }
    return 0;
}
