#include <stdio.h>

/* Une valeur qui porte son type avec elle : c'est une "union etiquetee" */
typedef enum { ENTIER, CHAINE } Etiquette;
typedef struct {
    Etiquette etiquette;  /* le type, connu seulement a l'execution */
    union { int entier; const char *chaine; } contenu;
} Valeur;

/* addition "dynamique" : le test de type a lieu PENDANT l'execution */
void additionner(Valeur gauche, Valeur droite) {
    if (gauche.etiquette == ENTIER && droite.etiquette == ENTIER)
        printf("resultat : %d\n", gauche.contenu.entier + droite.contenu.entier);
    else
        printf("erreur de type a l'execution : + attend deux entiers\n");
}

int main(void) {
    Valeur nombre = { ENTIER, { .entier = 5 } };
    Valeur autre_nombre = { ENTIER, { .entier = 1 } };
    Valeur texte = { CHAINE, { .chaine = "a" } };
    additionner(nombre, autre_nombre);
    additionner(nombre, texte);
    nombre = texte;  /* nombre "change de type" : permis */
    printf("nombre est maintenant une %s\n",
           nombre.etiquette == CHAINE ? "chaine" : "entier");
    return 0;
}
