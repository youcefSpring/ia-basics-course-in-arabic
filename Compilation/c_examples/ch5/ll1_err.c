#include <stdio.h>
#include <string.h>

/* Terminaux 0..5, non-terminaux 6..10 */
enum { ID, PLUS, FOIS, PAR_OUV, PAR_FERM, FIN,
       E, E_PRIME, T, T_PRIME, F };
const char *nom_symbole[] = { "id", "+", "*", "(", ")", "$",
                              "E", "E'", "T", "T'", "F" };

/* Parties droites des 8 regles (-1 marque la fin) */
int partie_droite[9][4] = {
    { -1 },                          /* 0 : case vide = erreur */
    { T, E_PRIME, -1 },              /* 1 : E  -> T E'         */
    { PLUS, T, E_PRIME, -1 },        /* 2 : E' -> + T E'       */
    { -1 },                          /* 3 : E' -> epsilon      */
    { F, T_PRIME, -1 },              /* 4 : T  -> F T'         */
    { FOIS, F, T_PRIME, -1 },        /* 5 : T' -> * F T'       */
    { -1 },                          /* 6 : T' -> epsilon      */
    { PAR_OUV, E, PAR_FERM, -1 },    /* 7 : F  -> ( E )        */
    { ID, -1 },                      /* 8 : F  -> id           */
};

/* Table M[non-terminal][terminal] : numero de regle, 0 = erreur */
int table_ll1[5][6] = {
/*            id  +  *  (  )  $  */
/* E  */    {  1, 0, 0, 1, 0, 0 },
/* E' */    {  0, 2, 0, 0, 3, 3 },
/* T  */    {  4, 0, 0, 4, 0, 0 },
/* T' */    {  0, 6, 5, 0, 6, 6 },
/* F  */    {  8, 0, 0, 7, 0, 0 },
};

int pile[100], sommet = -1;
void empiler(int symbole) { pile[++sommet] = symbole; }

/* Affiche une ligne de la trace : pile | entree restante | action */
void afficher(int *entree, int position, const char *libelle) {
    char ligne[64] = "";
    for (int rang = 0; rang <= sommet; rang++) {
        strcat(ligne, nom_symbole[pile[rang]]); strcat(ligne, " ");
    }
    printf("%-16s|", ligne);
    ligne[0] = '\0';
    for (int rang = position; ; rang++) {
        strcat(ligne, " "); strcat(ligne, nom_symbole[entree[rang]]);
        if (entree[rang] == FIN) break;
    }
    printf("%-16s| %s\n", ligne, libelle);
}

int main(void) {
    int entree[] = { ID, PLUS, FOIS, ID, FIN };       /* id + * id $    */
    int position = 0;                                 /* symbole lu     */
    char libelle[40];
    empiler(FIN); empiler(E);
    printf("%-16s|%-16s| %s\n", "Pile", " Entree", "Action");
    while (1) {
        int symbole_sommet = pile[sommet];
        int symbole_lu = entree[position];
        if (symbole_sommet == FIN && symbole_lu == FIN) {
            afficher(entree, position, "ACCEPTE"); return 0;
        }
        if (symbole_sommet < E) {             /* sommet = terminal */
            if (symbole_sommet != symbole_lu) {
                afficher(entree, position, "ERREUR"); return 1;
            }
            sprintf(libelle, "lire %s", nom_symbole[symbole_lu]);
            afficher(entree, position, libelle);
            sommet--; position++;
        } else {                              /* sommet = non-terminal */
            int num_regle = table_ll1[symbole_sommet - E][symbole_lu];
            if (num_regle == 0) {
                afficher(entree, position, "ERREUR"); return 1;
            }
            int *droite = partie_droite[num_regle];
            int longueur = 0;
            strcpy(libelle, nom_symbole[symbole_sommet]);
            strcat(libelle, " ->");
            while (droite[longueur] != -1) {
                strcat(libelle, " ");
                strcat(libelle, nom_symbole[droite[longueur]]);
                longueur++;
            }
            if (longueur == 0) strcat(libelle, " eps");
            afficher(entree, position, libelle);
            sommet--;
            for (int rang = longueur - 1; rang >= 0; rang--)
                empiler(droite[rang]);        /* a l'envers ! */
        }
    }
}
