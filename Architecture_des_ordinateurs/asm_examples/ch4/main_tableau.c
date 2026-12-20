#include <stdio.h>
long total(long *tableau, long taille);
int main(void) {
    long notes[5] = {12, 15, 9, 18, 6};
    printf("total = %ld\n", total(notes, 5));
    return 0;
}
