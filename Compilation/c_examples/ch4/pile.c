#include <stdio.h>

/* Verifie que ( ) [ ] { } sont bien equilibres, avec une pile */
int equilibre(const char *texte) {
    char pile[100];
    int sommet = 0;                             /* nombre d'elements */
    for (int position = 0; texte[position] != '\0'; position++) {
        char caractere = texte[position];
        if (caractere == '(' || caractere == '[' || caractere == '{')
            pile[sommet++] = caractere;         /* empiler */
        else if (caractere == ')' || caractere == ']' || caractere == '}') {
            if (sommet == 0) return 0;          /* fermante sans ouvrante */
            char ouvrante = pile[--sommet];     /* depiler */
            if ((caractere == ')' && ouvrante != '(') ||
                (caractere == ']' && ouvrante != '[') ||
                (caractere == '}' && ouvrante != '{'))
                return 0;                       /* mauvaise paire */
        }
    }
    return sommet == 0;                         /* tout a ete ferme ? */
}

int main(void) {
    const char *essais[] = { "notes[(i+1)*2]", "{ afficher(note); }",
                             "(prix+taxe))", "([)]", "((total)" };
    for (int num_essai = 0; num_essai < 5; num_essai++)
        printf("%-20s -> %s\n", essais[num_essai],
               equilibre(essais[num_essai]) ? "correct" : "incorrect");
    return 0;
}
