#include <stdio.h>
#include <ctype.h>

/* Reconnait un nombre : chiffre+ ( '.' chiffre+ )?
   Etats : 0 = debut, 1 = partie entiere, 2 = point lu, 3 = partie decimale */
int est_nombre(const char *mot) {
    int etat = 0;
    for (int position = 0; mot[position] != '\0'; position++) {
        char caractere = mot[position];
        switch (etat) {
            case 0:
                if (isdigit(caractere)) etat = 1;
                else return 0;                  /* pas de transition : rejet */
                break;
            case 1:
                if (isdigit(caractere)) etat = 1;
                else if (caractere == '.') etat = 2;
                else return 0;
                break;
            case 2:
                if (isdigit(caractere)) etat = 3;
                else return 0;
                break;
            case 3:
                if (isdigit(caractere)) etat = 3;
                else return 0;
                break;
        }
    }
    return etat == 1 || etat == 3;              /* etats d'acceptation */
}

int main(void) {
    const char *essais[] = { "42", "3.14", "7.", ".5", "12a", "2026" };
    for (int num_essai = 0; num_essai < 6; num_essai++)
        printf("%-5s -> %s\n", essais[num_essai],
               est_nombre(essais[num_essai]) ? "accepte" : "rejete");
    return 0;
}
