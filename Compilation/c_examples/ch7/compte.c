#include <stdio.h>
#include <stdlib.h>

typedef struct Noeud {
    char operateur;
    int  valeur;
    struct Noeud *gauche, *droit;
} Noeud;

Noeud *creer_noeud(char operateur, int nombre, Noeud *gauche, Noeud *droit) {
    Noeud *noeud = malloc(sizeof(Noeud));
    noeud->operateur = operateur;
    noeud->valeur = nombre;
    noeud->gauche = gauche;
    noeud->droit = droit;
    return noeud;
}

/* nb.feuilles = 1 pour une feuille, somme des fils sinon */
int feuilles(Noeud *noeud) {
    if (noeud->operateur == 'n') return 1;
    return feuilles(noeud->gauche) + feuilles(noeud->droit);
}
/* hauteur = 0 pour une feuille, 1 + max des fils sinon */
int hauteur(Noeud *noeud) {
    if (noeud->operateur == 'n') return 0;
    int hauteur_gauche = hauteur(noeud->gauche);
    int hauteur_droite = hauteur(noeud->droit);
    if (hauteur_gauche > hauteur_droite) return 1 + hauteur_gauche;
    return 1 + hauteur_droite;
}

int main(void) {
    /* arbre de 2+3*(4+1) construit a la main */
    Noeud *quatre_plus_un = creer_noeud('+', 0, creer_noeud('n', 4, NULL, NULL),
                                              creer_noeud('n', 1, NULL, NULL));
    Noeud *produit = creer_noeud('*', 0, creer_noeud('n', 3, NULL, NULL),
                                       quatre_plus_un);
    Noeud *arbre = creer_noeud('+', 0, creer_noeud('n', 2, NULL, NULL), produit);
    printf("feuilles = %d, hauteur = %d\n", feuilles(arbre), hauteur(arbre));
    return 0;
}
