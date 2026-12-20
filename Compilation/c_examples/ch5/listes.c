#include <stdio.h>
#include <stdlib.h>
const char *curseur; char jeton_courant;
void avancer(void) { do { jeton_courant = *curseur++; } while (jeton_courant == ' '); }
void erreur(const char *message) { printf("Erreur : %s (lu '%c')\n", message, jeton_courant ? jeton_courant : '$'); exit(1); }
void accepter(char attendu) { if (jeton_courant == attendu) avancer(); else erreur("terminal inattendu"); }
void S(void);
void L_prime(void) {                 /* L' -> , S L' | eps  */
    if (jeton_courant == ',') { accepter(','); S(); L_prime(); }
}
void L(void) {                       /* L  -> S L'          */
    S(); L_prime();
}
void S(void) {                       /* S  -> ( L ) | a     */
    if (jeton_courant == '(')      { accepter('('); L(); accepter(')'); }
    else if (jeton_courant == 'a') { accepter('a'); }
    else erreur("on attend '(' ou 'a'");
}
int main(void) { curseur = "(a,(a,a))"; avancer(); S(); printf(jeton_courant=='\0'?"accepte\n":"refuse\n"); return 0; }
