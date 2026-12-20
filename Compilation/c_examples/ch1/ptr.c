#include <stdio.h>

void avancer(const char **adresse_curseur) {
    (*adresse_curseur)++;    /* on deplace le curseur de lecture */
}

int main(void) {
    const char *texte_source = "abc";
    const char *curseur = texte_source;
    avancer(&curseur);
    printf("%c\n", *curseur);
    return 0;
}
