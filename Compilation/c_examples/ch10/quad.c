#include <stdio.h>

/* Un quadruplet : (operateur, argument1, argument2, resultat) */
typedef struct {
    char operateur[8];
    char argument1[8], argument2[8], resultat[8];
} Quadruplet;

Quadruplet code[100];
int nb_quads = 0;

void emettre(const char *operateur, const char *argument1,
             const char *argument2, const char *resultat) {
    snprintf(code[nb_quads].operateur, 8, "%s", operateur);
    snprintf(code[nb_quads].argument1, 8, "%s", argument1);
    snprintf(code[nb_quads].argument2, 8, "%s", argument2);
    snprintf(code[nb_quads].resultat,  8, "%s", resultat);
    nb_quads++;
}

int main(void) {
    /* a = b * -c + b * -c */
    emettre("moins", "c",  "",   "t1");
    emettre("*",     "b",  "t1", "t2");
    emettre("moins", "c",  "",   "t3");
    emettre("*",     "b",  "t3", "t4");
    emettre("+",     "t2", "t4", "t5");
    emettre("=",     "t5", "",   "a");

    printf("     %-6s %-5s %-5s %-5s\n", "op", "arg1", "arg2", "res");
    for (int numero = 0; numero < nb_quads; numero++)
        printf("(%d)  %-6s %-5s %-5s %-5s\n", numero, code[numero].operateur,
               code[numero].argument1, code[numero].argument2, code[numero].resultat);
    return 0;
}
