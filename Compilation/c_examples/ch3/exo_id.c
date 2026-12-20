#include <stdio.h>
#include <ctype.h>

/* Etat 0 : debut ; etat 1 : on a lu un identificateur valide */
int est_id(const char *mot) {
    int etat = 0;
    for (int position = 0; mot[position] != '\0'; position++) {
        char caractere = mot[position];
        switch (etat) {
            case 0:
                if (isalpha(caractere) || caractere == '_') etat = 1;
                else return 0;
                break;
            case 1:
                if (isalnum(caractere) || caractere == '_') etat = 1;
                else return 0;
                break;
        }
    }
    return etat == 1;
}

int main(void) {
    const char *essais[] = { "prix1", "_total", "2prix",
                             "nb_mots", "prix-taxe", "" };
    for (int num_essai = 0; num_essai < 6; num_essai++)
        printf("\"%s\" -> %s\n", essais[num_essai],
               est_id(essais[num_essai]) ? "id" : "non");
    return 0;
}
