#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>

const char *curseur;     /* position de lecture dans le texte */
char jeton_courant;      /* caractere courant (le jeton)      */
int niveau = 0;          /* profondeur, pour indenter la trace */

void avancer(void) {                 /* passe au jeton suivant */
    do { jeton_courant = *curseur++; } while (jeton_courant == ' ');
}
void erreur(const char *message) {
    printf("Erreur : %s (lu '%c')\n", message,
           jeton_courant ? jeton_courant : '$');
    exit(1);
}
void accepter(char attendu) {        /* verifie et consomme un terminal */
    if (jeton_courant == attendu) avancer();
    else erreur("terminal inattendu");
}
void trace(const char *nom) {
    printf("%*s%s\n", 2 * niveau, "", nom);
}

void E(void); void E_prime(void); void T(void); void T_prime(void); void F(void);

void E(void) {                       /* E  -> T E'           */
    trace("E"); niveau++;
    T(); E_prime();
    niveau--;
}
void E_prime(void) {                 /* E' -> + T E' | eps   */
    trace("E'"); niveau++;
    if (jeton_courant == '+') { accepter('+'); T(); E_prime(); }
    niveau--;
}
void T(void) {                       /* T  -> F T'           */
    trace("T"); niveau++;
    F(); T_prime();
    niveau--;
}
void T_prime(void) {                 /* T' -> * F T' | eps   */
    trace("T'"); niveau++;
    if (jeton_courant == '*') { accepter('*'); F(); T_prime(); }
    niveau--;
}
void F(void) {                       /* F  -> ( E ) | id     */
    trace("F"); niveau++;
    if (jeton_courant == '(') { accepter('('); E(); accepter(')'); }
    else if (isalpha(jeton_courant)) { trace("id"); avancer(); }
    else erreur("on attend un id ou '('");
    niveau--;
}

int main(void) {
    curseur = "a + b * c";
    avancer();
    E();
    if (jeton_courant == '\0') printf("Mot accepte.\n");
    else erreur("caracteres en trop");
    return 0;
}
