#include <stdio.h>                                   // printf

int accepts(const char *word) {                      // 1 = accepted, 0 = rejected
    int state = 0;                                   // initial state q0
    for (int i = 0; word[i] != '\0'; i++) {          // reads one letter at a time
        char letter = word[i];                       // the letter read
        switch (state) {                             // where are we?
        case 0:                                      // q0: nothing useful seen
            state = (letter == 'a') ? 1 : 0;         // a -> q1, b -> q0
            break;                                   // end of case q0
        case 1:                                      // q1: we have just read a
            state = (letter == 'a') ? 1 : 2;         // a -> q1, b -> q2
            break;                                   // end of case q1
        case 2:                                      // q2: we have just read ab
            state = (letter == 'a') ? 1 : 0;         // a -> q1, b -> q0
            break;                                   // end of case q2
        }                                            // end of the switch
    }                                                // end of the reading
    return state == 2;                               // q2 is the only final state
}                                                    // end of accepts

int main(void) {                                     // start of the program
    const char *words[] = {"ab", "aab", "aba", ""};  // the words to test
    for (int i = 0; i < 4; i++)                      // for each word
        printf("\"%s\": %s\n", words[i],             // displays the word
               accepts(words[i]) ? "yes" : "no");    // and the answer
    return 0;                                        // normal end
}                                                    // end of the program
