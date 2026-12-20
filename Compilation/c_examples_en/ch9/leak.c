#include <stdio.h>
#include <stdlib.h>

int main(void) {
    long lost_bytes = 0;
    for (int round = 0; round < 1000; round++) {
        int *block = malloc(1000 * sizeof(int));
        block[0] = round;
        lost_bytes += 1000 * sizeof(int);
        /* free(block) forgotten: every round loses 4000 bytes */
    }
    printf("lost memory : %ld bytes\n", lost_bytes);
    return 0;
}
