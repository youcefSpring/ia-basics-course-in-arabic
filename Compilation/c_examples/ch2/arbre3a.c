#include <stdio.h>
#include <stdlib.h>

/* Un noeud de l'arbre abstrait */
typedef struct Noeud {
    char operateur;          /* '+', '*', '=' ou 0 pour une feuille */
    const char *nom;         /* nom de la feuille (variable ou nombre) */
    struct Noeud *gauche, *droit; /* fils gauche et droit */
} Noeud;

Noeud *feuille(const char *nom) {
    Noeud *noeud = malloc(sizeof(Noeud));
    noeud->operateur = 0; noeud->nom = nom;
    noeud->gauche = noeud->droit = NULL;
    return noeud;
}

Noeud *binaire(char operateur, Noeud *gauche, Noeud *droit) {
    Noeud *noeud = malloc(sizeof(Noeud));
    noeud->operateur = operateur; noeud->nom = NULL;
    noeud->gauche = gauche;       noeud->droit = droit;
    return noeud;
}

int nb_temporaires = 0;      /* pour fabriquer t1, t2, ... */

/* Genere le code a trois adresses du sous-arbre noeud.
   Le nom qui contient le resultat est recopie dans resultat. */
void generer(Noeud *noeud, char *resultat) {
    if (noeud->operateur == 0) {    /* feuille : rien a calculer */
        sprintf(resultat, "%s", noeud->nom);
        return;
    }
    char nom_gauche[16], nom_droit[16];
    generer(noeud->gauche, nom_gauche);
    generer(noeud->droit, nom_droit);
    nb_temporaires++;
    printf("t%d = %s %c %s\n", nb_temporaires,
           nom_gauche, noeud->operateur, nom_droit);
    sprintf(resultat, "t%d", nb_temporaires);
}

int main(void) {
    /* position = initiale + vitesse * 60 */
    Noeud *droite = binaire('+', feuille("initiale"),
                        binaire('*', feuille("vitesse"), feuille("60.0")));
    char resultat[16];
    generer(droite, resultat);
    printf("position = %s\n", resultat);
    return 0;
}
