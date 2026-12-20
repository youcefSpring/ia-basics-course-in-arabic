#include <stdio.h>
#include <string.h>

/* Renvoie -1 si tout est equilibre, sinon la position de l'erreur */
int equilibre(const char *texte) {
    char pile[100];
    int sommet = 0;                             /* nombre d'elements */
    for (int position = 0; texte[position] != '\0'; position++) {
        char caractere = texte[position];
        if (caractere == '(' || caractere == '[' || caractere == '{')
            pile[sommet++] = caractere;         /* empiler */
        else if (caractere == ')' || caractere == ']' || caractere == '}') {
            if (sommet == 0) return position;   /* fermante seule */
            char ouvrante = pile[--sommet];     /* depiler */
            if ((caractere == ')' && ouvrante != '(') ||
                (caractere == ']' && ouvrante != '[') ||
                (caractere == '}' && ouvrante != '{'))
                return position;                /* mauvaise paire */
        }
    }
    /* une ouvrante non fermee : erreur a la fin du texte */
    return sommet == 0 ? -1 : (int) strlen(texte);
}

int main(void) {
    const char *essais[] = { "notes[(i+1)*2]", "{ afficher(note); }",
                             "(prix+taxe))", "([)]", "((total)" };
    for (int num_essai = 0; num_essai < 5; num_essai++) {
        int position_erreur = equilibre(essais[num_essai]);
        if (position_erreur < 0)
            printf("%-20s -> correct\n", essais[num_essai]);
        else
            printf("%-20s -> erreur en position %d\n",
                   essais[num_essai], position_erreur);
    }
    return 0;
}
