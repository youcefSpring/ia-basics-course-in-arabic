#include <stdio.h>
#include <time.h>
#define SIZE 4096
static int matrix[SIZE][SIZE];   /* 64 MiB */

int main(void) {
    for (int row = 0; row < SIZE; row++)          /* fill */
        for (int column = 0; column < SIZE; column++)
            matrix[row][column] = 1;
    long sum = 0;
    clock_t start = clock();
    for (int row = 0; row < SIZE; row++)          /* by rows */
        for (int column = 0; column < SIZE; column++)
            sum += matrix[row][column];
    double rows_time = (double)(clock() - start) / CLOCKS_PER_SEC;

    start = clock();
    for (int column = 0; column < SIZE; column++) /* by columns */
        for (int row = 0; row < SIZE; row++)
            sum += matrix[row][column];
    double columns_time = (double)(clock() - start) / CLOCKS_PER_SEC;

    printf("by rows    : %.3f s\n", rows_time);
    printf("by columns : %.3f s\n", columns_time);
    printf("ratio      : x%.1f (sum = %ld)\n", columns_time / rows_time, sum);
    return 0;
}
