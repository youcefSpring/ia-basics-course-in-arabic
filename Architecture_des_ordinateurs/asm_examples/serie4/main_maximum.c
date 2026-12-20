#include <stdio.h>
long maximum(long *tableau, long taille);
int main(void) {
    long notes[6] = {12, 15, 9, 18, 6, 14};
    long temperatures[4] = {-7, -2, -12, -5};
    printf("maximum des notes = %ld\n", maximum(notes, 6));
    printf("maximum des temperatures = %ld\n", maximum(temperatures, 4));
    return 0;
}
