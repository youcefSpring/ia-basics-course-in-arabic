#include <stdio.h>
#include <ctype.h>
#include <string.h>

/* Grammaire :  D -> int L ;      L -> id | id , L
   Mini-lexique : mots en lettres, et les symboles , ; */
const char *curseur;
char lexeme[32];                       /* lexeme courant */

void lire_suivant(void) {                   /* lit le lexeme suivant dans lex */
    while (*curseur == ' ') curseur++;
    int longueur = 0;
    if (isalpha(*curseur)) while (isalpha(*curseur)) lexeme[longueur++] = *curseur++;
    else if (*curseur != '\0') lexeme[longueur++] = *curseur++;
    lexeme[longueur] = '\0';                  /* "" = fin du texte */
}

int est_id(void) { return isalpha(lexeme[0]) && strcmp(lexeme, "int") != 0; }

int erreur(const char *attendu) {
    printf("  erreur : %s attendu, trouve '%s'\n", attendu, lexeme);
    /* mode panique : on saute jusqu'au ';' puis on repart */
    while (strcmp(lexeme, ";") != 0 && lexeme[0] != '\0') lire_suivant();
    if (lexeme[0] != '\0') lire_suivant();
    return 0;
}

int liste_variables(void) {                       /* L -> id | id , L */
    if (!est_id()) return erreur("identificateur");
    printf("  variable %s\n", lexeme);
    lire_suivant();
    if (strcmp(lexeme, ",") == 0) { lire_suivant(); return liste_variables(); }
    return 1;
}

void declaration(void) {                      /* D -> int L ; */
    if (strcmp(lexeme, "int") != 0) { erreur("int"); return; }
    lire_suivant();
    if (!liste_variables()) return;
    if (strcmp(lexeme, ";") != 0) { erreur("';'"); return; }
    lire_suivant();
    printf("  declaration correcte\n");
}

int main(void) {
    curseur = "int age, note; int , total; int prix taxe; int compteur;";
    lire_suivant();
    while (lexeme[0] != '\0') declaration();
    return 0;
}
