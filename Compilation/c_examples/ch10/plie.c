#include <stdio.h>
#include <stdlib.h>

typedef enum { NUM, VAR, OP } Genre;
typedef struct Noeud {
    Genre genre; int valeur; char nom, operateur;
    struct Noeud *gauche, *droite;
} Noeud;

Noeud *num(int valeur) {
    Noeud *noeud = calloc(1, sizeof *noeud);
    noeud->genre = NUM; noeud->valeur = valeur; return noeud;
}
Noeud *var(char nom) {
    Noeud *noeud = calloc(1, sizeof *noeud);
    noeud->genre = VAR; noeud->nom = nom; return noeud;
}
Noeud *operation(char operateur, Noeud *gauche, Noeud *droite) {
    Noeud *noeud = calloc(1, sizeof *noeud);
    noeud->genre = OP; noeud->operateur = operateur;
    noeud->gauche = gauche; noeud->droite = droite;
    return noeud;
}

void afficher(Noeud *noeud) {
    if (noeud->genre == NUM)      printf("%d", noeud->valeur);
    else if (noeud->genre == VAR) printf("%c", noeud->nom);
    else {
        printf("("); afficher(noeud->gauche);
        printf(" %c ", noeud->operateur);
        afficher(noeud->droite); printf(")");
    }
}

/* Pliage des constantes : si les deux fils sont des nombres, on calcule */
Noeud *plier(Noeud *noeud) {
    if (noeud->genre != OP) return noeud;
    noeud->gauche = plier(noeud->gauche);
    noeud->droite = plier(noeud->droite);
    Noeud *gauche = noeud->gauche, *droite = noeud->droite;
    if (gauche->genre == NUM && droite->genre == NUM) {
        int valeur_gauche = gauche->valeur, valeur_droite = droite->valeur;
        int resultat = noeud->operateur == '+' ? valeur_gauche + valeur_droite
                     : noeud->operateur == '-' ? valeur_gauche - valeur_droite
                     :                           valeur_gauche * valeur_droite;
        return num(resultat);
    }
    /* simplifications algebriques : x * 1 = x, x + 0 = x */
    if (noeud->operateur == '*' && droite->genre == NUM && droite->valeur == 1) return gauche;
    if (noeud->operateur == '+' && droite->genre == NUM && droite->valeur == 0) return gauche;
    return noeud;
}

int main(void) {
    /* x * (2 + 3) + (4 - 4) * 7   puis   y * (5 - 4) */
    Noeud *expr1 = operation('+', operation('*', var('x'), operation('+', num(2), num(3))),
                                  operation('*', operation('-', num(4), num(4)), num(7)));
    Noeud *expr2 = operation('*', var('y'), operation('-', num(5), num(4)));
    afficher(expr1); printf("   devient   "); afficher(plier(expr1)); printf("\n");
    afficher(expr2); printf("   devient   "); afficher(plier(expr2)); printf("\n");
    return 0;
}
