#include <stdio.h>
#include <string.h>

typedef struct {
    char nom[32];
    char type[16];
} Symbole;

Symbole table[100];
int nb_symboles = 0;

/* renvoie l'indice du symbole, ou -1 s'il est absent */
int chercher(const char *nom) {
    for (int i = 0; i < nb_symboles; i++)
        if (strcmp(table[i].nom, nom) == 0) return i;
    return -1;
}

/* ajoute le symbole s'il n'existe pas encore */
int inserer(const char *nom, const char *type) {
    int indice = chercher(nom);
    if (indice >= 0) return indice;
    strcpy(table[nb_symboles].nom, nom);
    strcpy(table[nb_symboles].type, type);
    return nb_symboles++;
}

int main(void) {
    inserer("position", "float");
    inserer("initiale", "float");
    inserer("vitesse",  "float");
    inserer("vitesse",  "float");   /* deja present : pas de doublon */
    for (int i = 0; i < nb_symboles; i++)
        printf("%d | %-9s | %s\n", i + 1, table[i].nom, table[i].type);
    printf("chercher(\"vitesse\") -> %d\n", chercher("vitesse") + 1);
    printf("chercher(\"temps\")   -> %d\n", chercher("temps") + 1);
    return 0;
}
