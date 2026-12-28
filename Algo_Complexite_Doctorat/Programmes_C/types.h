#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

typedef struct Maillon {        // une case de liste chaînée
    int val;
    struct Maillon *suiv;
} Maillon;

typedef struct Noeud {          // un noeud d'arbre binaire
    int val;
    struct Noeud *g, *d;        // fils gauche, fils droit
} Noeud;
