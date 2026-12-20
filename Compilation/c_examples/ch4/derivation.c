#include <stdio.h>
#include <string.h>
#include <ctype.h>

/* Grammaire des expressions (i = identificateur) :
     regle 1 : E -> E+T     regle 2 : E -> T
     regle 3 : T -> T*F     regle 4 : T -> F
     regle 5 : F -> (E)     regle 6 : F -> i
   Les non-terminaux sont les majuscules. */
const char  GAUCHE[] = { 0, 'E', 'E', 'T', 'T', 'F', 'F' };
const char *DROITE[] = { "", "E+T", "T", "T*F", "F", "(E)", "i" };

/* Remplace le non-terminal le plus a gauche (ou le plus a droite)
   par la partie droite de la regle r. */
void appliquer(char *forme, int num_regle, int a_gauche) {
    int longueur = strlen(forme), position_nt = -1;
    for (int k = 0; k < longueur; k++)
        if (isupper(forme[k])) { position_nt = k; if (a_gauche) break; }
    if (position_nt < 0 || forme[position_nt] != GAUCHE[num_regle]) {
        printf("  regle %d impossible ici !\n", num_regle);
        return;
    }
    char reste[100];
    strcpy(reste, forme + position_nt + 1);   /* ce qui suit le non-terminal */
    strcpy(forme + position_nt, DROITE[num_regle]);  /* on ecrit la partie droite */
    strcat(forme, reste);                     /* puis on recolle la suite */
}

void deriver(const int *liste_regles, int nb_etapes, int a_gauche) {
    char forme[100] = "E";
    printf("   %s\n", forme);
    for (int k = 0; k < nb_etapes; k++) {
        appliquer(forme, liste_regles[k], a_gauche);
        printf("=> %-8s (regle %d)\n", forme, liste_regles[k]);
    }
}

int main(void) {
    int regles_gauche[] = { 1, 2, 4, 6, 3, 4, 6, 6 };   /* pour i+i*i */
    int regles_droite[] = { 1, 3, 6, 4, 6, 2, 4, 6 };
    printf("Plus a gauche :\n");
    deriver(regles_gauche, 8, 1);
    printf("Plus a droite :\n");
    deriver(regles_droite, 8, 0);
    return 0;
}
