#include <stdio.h>
#include <stdlib.h>

#define NB_ROLLS 36000

int main(void)
{
    int count[13] = {0};                /* count[s] for s = 2..12 */

    srand(42);
    for (int i = 0; i < NB_ROLLS; i++) {
        int die1 = rand() % 6 + 1;
        int die2 = rand() % 6 + 1;
        count[die1 + die2]++;
    }
    printf("  sum  frequency   theory\n");
    for (int s = 2; s <= 12; s++) {
        int favorable = (s <= 7) ? s - 1 : 13 - s;
        printf("%5d  %9.4f  %7.4f\n", s,
               (double)count[s] / NB_ROLLS, favorable / 36.0);
    }
    return 0;
}
