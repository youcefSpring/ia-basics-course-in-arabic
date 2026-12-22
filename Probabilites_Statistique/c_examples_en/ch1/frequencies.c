#include <stdio.h>

#define NB_STUDENTS 20
#define MAX_VALUE 4   /* largest number of siblings */

int main(void)
{
    /* raw series: number of siblings of 20 students */
    int siblings[NB_STUDENTS] = {2, 1, 0, 3, 1, 2, 4, 1, 3, 2,
                                 0, 1, 2, 3, 1, 4, 2, 0, 1, 3};
    int count[MAX_VALUE + 1] = {0};   /* n_i, all 0 at start */
    int i, cumul = 0;

    /* 1) count: each value read adds 1 to its cell */
    for (i = 0; i < NB_STUDENTS; i++)
        count[siblings[i]]++;

    /* 2) print n_i, f_i, percentage and cumulative count */
    printf("x_i  n_i   f_i    %%    N_i\n");
    for (i = 0; i <= MAX_VALUE; i++) {
        double frequency = (double)count[i] / NB_STUDENTS;
        cumul += count[i];
        printf("%3d  %3d  %.2f  %3.0f  %3d\n",
               i, count[i], frequency, 100 * frequency, cumul);
    }
    printf("Total: %d students\n", cumul);
    return 0;
}
