#include <stdio.h>                                  // printf

int next[3][2] = {                                  // the transition table
    {1, 0},                                         // q0: a -> q1, b -> q0
    {1, 2},                                         // q1: a -> q1, b -> q2
    {1, 0}                                          // q2: a -> q1, b -> q0
};                                                  // end of the table
int is_final[3] = {0, 0, 1};                        // only q2 is final

int accepts(const char *word) {                     // the same code for any DFA
    int state = 0;                                  // initial state q0
    for (int i = 0; word[i] != '\0'; i++) {         // reads one letter at a time
        int column = word[i] - 'a';                 // 'a' -> 0, 'b' -> 1
        printf("q%d --%c--> ", state, word[i]);     // shows the path
        state = next[state][column];                // reads the cell of the table
    }                                               // end of the reading
    printf("q%d  ", state);                         // the last state
    return is_final[state];                         // final = accepted
}                                                   // end of accepts

int main(void) {                                    // start of the program
    printf("%s\n", accepts("aab") ? "yes" : "no");  // tests aab
    printf("%s\n", accepts("aba") ? "yes" : "no");  // tests aba
    return 0;                                       // normal end
}                                                   // end of the program
