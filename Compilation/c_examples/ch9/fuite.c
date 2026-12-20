#include <stdio.h>
#include <stdlib.h>

int main(void) {
    long octets_perdus = 0;
    for (int tour = 0; tour < 1000; tour++) {
        int *bloc = malloc(1000 * sizeof(int));
        bloc[0] = tour;
        octets_perdus += 1000 * sizeof(int);
        /* oubli de free(bloc) : chaque tour perd 4000 octets */
    }
    printf("memoire perdue : %ld octets\n", octets_perdus);
    return 0;
}
