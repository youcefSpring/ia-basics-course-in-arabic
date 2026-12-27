#include <stdio.h>                                    // printf

const char *input;                                    // next letter to read

int A(void);                                          // A is written below

int X(void) {                                         // rule X -> aX | empty word
    if (*input == 'a') {                              // letter a: take X -> aX
        input++;                                      // swallows the a
        return X();                                   // then reads another X
    }                                                 // otherwise
    return 1;                                         // X -> empty word
}                                                     // end of X

int A(void) {                                         // rule A -> bX
    if (*input != 'b') return 0;                      // we need a b at the start
    input++;                                          // swallows the b
    return X();                                       // then reads an X
}                                                     // end of A

int main(void) {                                      // start of the program
    const char *words[] = {"baa", "b", "ab", "bab"};  // the words to test
    for (int i = 0; i < 4; i++) {                     // for each word
        input = words[i];                             // we go to the start
        int good = A() && *input == '\0';             // A succeeds AND all is read
        printf("%-4s %s\n", words[i], good ? "yes" : "no");  // displays the answer
    }                                                 // end of the tests
    return 0;                                         // normal end
}                                                     // end of the program
