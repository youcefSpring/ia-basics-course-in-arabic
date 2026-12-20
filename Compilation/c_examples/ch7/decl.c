#include <stdio.h>
#include <string.h>

/* D -> T L      L.type = T.type      (attribut herite)
   L -> L , id   ajouter(id, L.type)
   L -> id       ajouter(id, L.type)                   */

void ajouter(const char *nom, const char *type) {
    printf("table : %-3s de type %s\n", nom, type);
}

/* L recoit son type en PARAMETRE : c'est l'attribut herite */
void liste_identificateurs(char noms[][8], int nb_noms, const char *type_herite) {
    for (int i = 0; i < nb_noms; i++)
        ajouter(noms[i], type_herite);
}

int main(void) {
    /* declaration analysee :  float a, b, c ; */
    const char *type_de_T = "float";  /* T.type (synthetise) */
    char noms[3][8] = { "a", "b", "c" };
    liste_identificateurs(noms, 3, type_de_T);  /* L.type = T.type */
    return 0;
}
