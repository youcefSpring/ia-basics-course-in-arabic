#include <stdio.h>

/* Une pile d'activation simulee : chaque case est un cadre */
typedef struct {
    const char *fonction;
    int parametre;
    int ligne_retour;     /* numero de ligne ou reprendre */
} Cadre;

Cadre pile[100];
int sommet = 0;           /* nombre de cadres empiles */

void empiler(const char *nom_fonction, int valeur_parametre, int ligne_retour) {
    pile[sommet].fonction = nom_fonction;
    pile[sommet].parametre = valeur_parametre;
    pile[sommet].ligne_retour = ligne_retour;
    sommet++;
}

void depiler(void) {
    sommet--;
}

void afficher(void) {
    printf("pile :");
    for (int i = 0; i < sommet; i++)
        printf(" [%s(%d)]", pile[i].fonction, pile[i].parametre);
    printf("\n");
}

int main(void) {
    empiler("main", 0, 0);   afficher();
    empiler("fact", 3, 12);  afficher();
    empiler("fact", 2, 7);   afficher();
    empiler("fact", 1, 7);   afficher();
    depiler();               afficher();   /* retour de fact(1) */
    depiler();               afficher();
    depiler();               afficher();
    return 0;
}
