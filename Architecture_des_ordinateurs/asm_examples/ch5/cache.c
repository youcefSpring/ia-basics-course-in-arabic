#include <stdio.h>
#include <time.h>
#define TAILLE 4096
static int matrice[TAILLE][TAILLE];   /* 64 Mio */

int main(void) {
    for (int ligne = 0; ligne < TAILLE; ligne++)        /* remplissage */
        for (int colonne = 0; colonne < TAILLE; colonne++)
            matrice[ligne][colonne] = 1;
    long somme = 0;
    clock_t debut = clock();
    for (int ligne = 0; ligne < TAILLE; ligne++)        /* par lignes */
        for (int colonne = 0; colonne < TAILLE; colonne++)
            somme += matrice[ligne][colonne];
    double duree_lignes = (double)(clock() - debut) / CLOCKS_PER_SEC;

    debut = clock();
    for (int colonne = 0; colonne < TAILLE; colonne++)  /* par colonnes */
        for (int ligne = 0; ligne < TAILLE; ligne++)
            somme += matrice[ligne][colonne];
    double duree_colonnes = (double)(clock() - debut) / CLOCKS_PER_SEC;

    printf("par lignes   : %.3f s\n", duree_lignes);
    printf("par colonnes : %.3f s\n", duree_colonnes);
    printf("rapport      : x%.1f (somme = %ld)\n", duree_colonnes / duree_lignes, somme);
    return 0;
}
