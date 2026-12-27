#include <stdio.h>                           // printf

void letters(char letter, int times) {       // writes the same letter several times
    for (int i = 0; i < times; i++)          // repeats
        printf("%c", letter);                // one letter
}                                            // end of letters

int main(void) {                             // start of the program
    int n = 3;                               // we want aaabbb
    printf("S\n");                           // we start from the axiom
    for (int step = 1; step <= n; step++) {  // applies S -> aSb n times
        printf("=> ");                       // one derivation step
        letters('a', step);                  // the a's already written
        printf("S");                         // S stays in the middle
        letters('b', step);                  // the b's already written
        printf("\n");                        // next line
    }                                        // end of the steps
    printf("=> ");                           // last step: S -> empty word
    letters('a', n);                         // all the a's
    letters('b', n);                         // all the b's
    printf("\n");                            // end of the line
    return 0;                                // normal end
}                                            // end of the program
