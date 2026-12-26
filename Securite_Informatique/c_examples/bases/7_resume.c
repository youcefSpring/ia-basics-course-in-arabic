#include <stdio.h>

int decaler(int x, int k)               /* une fonction */
{
    return (x + k) % 26;                /* % : le reste de la division */
}

int main(void)
{
    char m[] = "PC 2027";               /* un texte = tableau de lettres */
    int nb = 0;                         /* un compteur */
    for (int i = 0; m[i] != '\0'; i++)  /* chaque lettre, jusqu'a la fin */
        if (m[i] >= 'A' && m[i] <= 'Z') {
            int n = m[i] - 'A';         /* lettre -> nombre (A = 0) */
            printf("%c = %d, puis %d = %c\n", m[i], n,
                   decaler(n, 3), 'A' + decaler(n, 3));
            nb++;
        }
    printf("%d lettres majuscules\n", nb);
    return 0;
}
