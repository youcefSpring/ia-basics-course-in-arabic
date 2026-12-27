#include <stdio.h>                            // gives us printf

int main(void) {                              // start of the program
    char word[] = "abba";                     // the word to read, letter by letter
    int count_a = 0;                          // how many 'a' seen so far
    for (int i = 0; word[i] != '\0'; i++) {   // moves on until the end of the word
        printf("cell %d: %c\n", i, word[i]);  // shows the letter read
        if (word[i] == 'a') count_a++;        // one more 'a'
    }                                         // end of the loop
    printf("number of a: %d\n", count_a);     // displays the total
    return 0;                                 // normal end
}                                             // end of the program
