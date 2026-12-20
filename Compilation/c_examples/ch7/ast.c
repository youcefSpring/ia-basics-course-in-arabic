#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>

/* Un noeud de l'arbre abstrait */
typedef struct Noeud {
    char operateur;                /* '+', '*' ou 'n' pour un nombre */
    int  valeur;                   /* utilise si operateur == 'n' */
    struct Noeud *gauche, *droit;  /* fils gauche et droit */
} Noeud;

Noeud *feuille(int nombre) {
    Noeud *noeud = malloc(sizeof(Noeud));
    noeud->operateur = 'n';
    noeud->valeur = nombre;
    noeud->gauche = noeud->droit = NULL;
    return noeud;
}

Noeud *noeud_binaire(char operateur, Noeud *gauche, Noeud *droit) {
    Noeud *noeud = malloc(sizeof(Noeud));
    noeud->operateur = operateur;
    noeud->valeur = 0;
    noeud->gauche = gauche;
    noeud->droit = droit;
    return noeud;
}

const char *curseur;
Noeud *expression(void);

Noeud *facteur(void) {  /* F.arbre */
    if (*curseur == '(') {
        curseur++;
        Noeud *arbre = expression();
        curseur++;
        return arbre;
    }
    int nombre = 0;
    while (isdigit(*curseur)) {
        nombre = nombre * 10 + (*curseur - '0');
        curseur++;
    }
    return feuille(nombre);
}
Noeud *terme(void) {
    Noeud *arbre = facteur();
    while (*curseur == '*') {
        curseur++;
        arbre = noeud_binaire('*', arbre, facteur());
    }
    return arbre;
}
Noeud *expression(void) {
    Noeud *arbre = terme();
    while (*curseur == '+') {
        curseur++;
        arbre = noeud_binaire('+', arbre, terme());
    }
    return arbre;
}

/* Affichage indente : la profondeur est un attribut herite */
void afficher(Noeud *noeud, int profondeur) {
    for (int i = 0; i < profondeur; i++) printf("   ");
    if (noeud->operateur == 'n') printf("%d\n", noeud->valeur);
    else {
        printf("%c\n", noeud->operateur);
        afficher(noeud->gauche, profondeur + 1);
        afficher(noeud->droit, profondeur + 1);
    }
}

int evaluer(Noeud *noeud) {  /* attribut synthetise val */
    if (noeud->operateur == 'n') return noeud->valeur;
    int valeur_gauche = evaluer(noeud->gauche);
    int valeur_droite = evaluer(noeud->droit);
    if (noeud->operateur == '+') return valeur_gauche + valeur_droite;
    return valeur_gauche * valeur_droite;
}

void liberer(Noeud *noeud) {
    if (noeud == NULL) return;
    liberer(noeud->gauche); liberer(noeud->droit); free(noeud);
}

int main(void) {
    curseur = "2+3*(4+1)";
    Noeud *arbre = expression();
    afficher(arbre, 0);
    printf("valeur = %d\n", evaluer(arbre));
    liberer(arbre);
    return 0;
}
