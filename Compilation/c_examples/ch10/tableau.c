#include <stdio.h>

int main(void) {
    int tableau[4] = {10, 20, 30, 40};
    int matrice[2][3] = { {1, 2, 3}, {4, 5, 6} };
    char *debut = (char *)tableau;
    for (int i = 0; i < 4; i++)
        printf("tableau[%d] = %d  a  debut + %ld\n",
               i, tableau[i], (char *)&tableau[i] - debut);
    /* matrice[i][j] est a debut + (i * 3 + j) * 4 */
    char *debut_matrice = (char *)matrice;
    printf("matrice[1][2] = %d  a  debut + %ld\n",
           matrice[1][2], (char *)&matrice[1][2] - debut_matrice);
    return 0;
}
