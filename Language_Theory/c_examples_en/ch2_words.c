#include <stdio.h>                               // printf
#include <string.h>                              // strlen, strcpy, strcat

void mirror(const char *word, char *result) {    // writes the word backwards
    int length = strlen(word);                   // |word|
    for (int i = 0; i < length; i++)             // for each cell
        result[i] = word[length - 1 - i];        // takes the opposite letter
    result[length] = '\0';                       // marks the end of the word
}                                                // end of mirror

int count(const char *word, char letter) {       // computes |word|_letter
    int total = 0;                               // nothing counted yet
    for (int i = 0; word[i] != '\0'; i++)        // reads the whole word
        if (word[i] == letter) total++;          // one letter found
    return total;                                // gives the result
}                                                // end of count

int main(void) {                                 // start of the program
    char u[] = "ab", v[] = "baa";                // two words
    char uv[20], reversed[20];                   // room for the results
    strcpy(uv, u);                               // uv = u
    strcat(uv, v);                               // uv = u.v (concatenation)
    mirror(uv, reversed);                        // reversed = mirror of uv
    printf("u.v      = %s\n", uv);               // displays the joined word
    printf("length   = %d\n", (int)strlen(uv));  // displays |uv|
    printf("count a  = %d\n", count(uv, 'a'));   // displays |uv|_a
    printf("mirror   = %s\n", reversed);         // displays the mirror
    return 0;                                    // normal end
}                                                // end of the program
