#include <stdio.h>

int decaler(int x, int k)          /* renvoie un nombre */
{
    return (x + k + 26) % 26;
}

void effacer(char t[])             /* modifie le texte lui-meme */
{
    for (int i = 0; t[i] != '\0'; i++)
        t[i] = '*';
}

int main(void)
{
    char mdp[] = "SALAM";
    printf("decaler(24, 3) = %d\n", decaler(24, 3));
    printf("decaler(1, -3) = %d\n", decaler(1, -3));
    effacer(mdp);
    printf("mdp = %s\n", mdp);
    return 0;
}
