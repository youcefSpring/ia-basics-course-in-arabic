#include <stdio.h>

int main(void) {
    int array[4] = {10, 20, 30, 40};
    int matrix[2][3] = { {1, 2, 3}, {4, 5, 6} };
    char *start = (char *)array;
    for (int i = 0; i < 4; i++)
        printf("array[%d] = %d  at  start + %ld\n",
               i, array[i], (char *)&array[i] - start);
    /* matrix[i][j] is at start + (i * 3 + j) * 4 */
    char *matrix_start = (char *)matrix;
    printf("matrix[1][2] = %d  at  start + %ld\n",
           matrix[1][2], (char *)&matrix[1][2] - matrix_start);
    return 0;
}
