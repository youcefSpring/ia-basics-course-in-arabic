#include <stdio.h>
#include <string.h>

enum { ID, PLUS, FOIS, PAR_OUV, PAR_FERM, FIN };   /* terminaux (ACTION)  */
enum { E, T, F };                                  /* non-terminaux (GOTO) */
const char *nom_terminal[] = { "id", "+", "*", "(", ")", "$" };

/* Regles : partie gauche, longueur de la partie droite, texte */
int partie_gauche[7] = { -1, E, E, T, T, F, F };
int longueur[7]      = {  0, 3, 1, 3, 1, 3, 1 };
const char *texte_regle[7] = { "", "E -> E + T", "E -> T", "T -> T * F",
                               "T -> F", "F -> ( E )", "F -> id" };

/* Codage de ACTION : d(n) = decaler vers n, r(n) = reduire par la regle n */
#define d(n) (n)
#define r(n) (-(n))
#define ACC 100
                    /*  id     +      *      (      )      $   */
int ACTION[12][6] = {
    /* 0  */ { d(5),  0,     0,     d(4),  0,     0    },
    /* 1  */ { 0,     d(6),  0,     0,     0,     ACC  },
    /* 2  */ { 0,     r(2),  d(7),  0,     r(2),  r(2) },
    /* 3  */ { 0,     r(4),  r(4),  0,     r(4),  r(4) },
    /* 4  */ { d(5),  0,     0,     d(4),  0,     0    },
    /* 5  */ { 0,     r(6),  r(6),  0,     r(6),  r(6) },
    /* 6  */ { d(5),  0,     0,     d(4),  0,     0    },
    /* 7  */ { d(5),  0,     0,     d(4),  0,     0    },
    /* 8  */ { 0,     d(6),  0,     0,     d(11), 0    },
    /* 9  */ { 0,     r(1),  d(7),  0,     r(1),  r(1) },
    /* 10 */ { 0,     r(3),  r(3),  0,     r(3),  r(3) },
    /* 11 */ { 0,     r(5),  r(5),  0,     r(5),  r(5) },
};
                    /*  E   T   F  */
int GOTO[12][3] = {
    /* 0 */ { 1, 2, 3 },   /* 1 */ { 0, 0, 0 },   /* 2 */ { 0, 0, 0 },
    /* 3 */ { 0, 0, 0 },   /* 4 */ { 8, 2, 3 },   /* 5 */ { 0, 0, 0 },
    /* 6 */ { 0, 9, 3 },   /* 7 */ { 0, 0, 10 },  /* 8 */ { 0, 0, 0 },
    /* 9 */ { 0, 0, 0 },   /* 10 */ { 0, 0, 0 },  /* 11 */ { 0, 0, 0 },
};

int pile[100], sommet = -1;      /* pile d'ETATS */

/* Affiche une ligne de la trace : pile | entree restante | action */
void afficher(int *entree, int position, const char *libelle) {
    char ligne[64] = "";
    for (int rang = 0; rang <= sommet; rang++)
        sprintf(ligne + strlen(ligne), "%d ", pile[rang]);
    printf("%-14s|", ligne);
    ligne[0] = '\0';
    for (int rang = position; ; rang++) {
        strcat(ligne, " "); strcat(ligne, nom_terminal[entree[rang]]);
        if (entree[rang] == FIN) break;
    }
    printf("%-16s| %s\n", ligne, libelle);
}

int main(void) {
    int entree[] = { ID, PLUS, PAR_FERM, FIN };                 /* id + ) $       */
    int position = 0;                                 /* symbole lu     */
    char libelle[40];
    pile[++sommet] = 0;                               /* etat initial   */
    printf("%-14s|%-16s| %s\n", "Pile", " Entree", "Action");
    while (1) {
        int etat = pile[sommet];
        int symbole_lu = entree[position];
        int code_action = ACTION[etat][symbole_lu];
        if (code_action == ACC) { afficher(entree, position, "ACCEPTE"); return 0; }
        if (code_action == 0)   { afficher(entree, position, "ERREUR");  return 1; }
        if (code_action > 0) {                        /* decaler */
            sprintf(libelle, "decaler %d", code_action);
            afficher(entree, position, libelle);
            pile[++sommet] = code_action;
            position++;
        } else {                                      /* reduire */
            int num_regle = -code_action;
            sprintf(libelle, "reduire %s", texte_regle[num_regle]);
            afficher(entree, position, libelle);
            sommet -= longueur[num_regle];            /* depiler |droite| etats */
            int etat_decouvert = pile[sommet];
            int A = partie_gauche[num_regle];
            pile[++sommet] = GOTO[etat_decouvert][A]; /* empiler GOTO(etat, A)  */
        }
    }
}
