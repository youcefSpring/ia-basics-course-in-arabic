#include <stdio.h>
#include <stdlib.h>

typedef struct Noeud {
    char operateur;           /* '+', '*', '-' ou 0 pour un nombre */
    int  valeur;
    struct Noeud *gauche, *droit;
} Noeud;

Noeud *nombre(int valeur) {
    Noeud *noeud = malloc(sizeof(Noeud));
    noeud->operateur = 0; noeud->valeur = valeur;
    noeud->gauche = noeud->droit = NULL;
    return noeud;
}
Noeud *operation(char operateur, Noeud *gauche, Noeud *droit) {
    Noeud *noeud = malloc(sizeof(Noeud));
    noeud->operateur = operateur; noeud->valeur = 0;
    noeud->gauche = gauche;       noeud->droit = droit;
    return noeud;
}

/* Le sens d'un arbre : on evalue les fils, puis le noeud */
int evaluer(Noeud *noeud) {
    switch (noeud->operateur) {
        case '+': return evaluer(noeud->gauche) + evaluer(noeud->droit);
        case '-': return evaluer(noeud->gauche) - evaluer(noeud->droit);
        case '*': return evaluer(noeud->gauche) * evaluer(noeud->droit);
        default:  return noeud->valeur;
    }
}

int main(void) {
    /* deux arbres pour le meme mot 2 + 3 * 4 */
    /* arbre 1 : + a la racine ; arbre 2 : * a la racine */
    Noeud *arbre1 = operation('+', nombre(2), operation('*', nombre(3), nombre(4)));
    Noeud *arbre2 = operation('*', operation('+', nombre(2), nombre(3)), nombre(4));
    printf("arbre 1 : 2 + 3 * 4 = %d\n", evaluer(arbre1));
    printf("arbre 2 : 2 + 3 * 4 = %d\n", evaluer(arbre2));
    /* deux arbres pour 8 - 4 - 2 : associatif a gauche, puis a droite */
    Noeud *arbre3 = operation('-', operation('-', nombre(8), nombre(4)), nombre(2));
    Noeud *arbre4 = operation('-', nombre(8), operation('-', nombre(4), nombre(2)));
    printf("arbre 3 : 8 - 4 - 2 = %d\n", evaluer(arbre3));
    printf("arbre 4 : 8 - 4 - 2 = %d\n", evaluer(arbre4));
    printf("C calcule : 2 + 3 * 4 = %d et 8 - 4 - 2 = %d\n", 2 + 3 * 4, 8 - 4 - 2);
    return 0;
}
