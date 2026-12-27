#include <stdio.h>                                    // printf

int arrow[3][2][3] = {                                // arrow[from][letter][to]
    {{1, 1, 0}, {1, 0, 0}},                           // q0: a -> q0,q1   b -> q0
    {{0, 0, 0}, {0, 0, 1}},                           // q1: a -> nothing b -> q2
    {{0, 0, 0}, {0, 0, 0}}                            // q2: no arrow
};                                                    // end of the table

int accepts(const char *word) {                       // 1 = accepted, 0 = rejected
    int active[3] = {1, 0, 0};                        // at the start: only q0
    for (int i = 0; word[i] != '\0'; i++) {           // reads one letter at a time
        int updated[3] = {0, 0, 0};                   // the states after the letter
        for (int from = 0; from < 3; from++)          // each starting state
            for (int to = 0; to < 3; to++)            // each target state
                if (active[from] && arrow[from][word[i] - 'a'][to])  // arrow?
                    updated[to] = 1;                  // this state becomes active
        printf("after %c: {", word[i]);               // shows the set
        for (int s = 0; s < 3; s++) {                 // copies each state
            active[s] = updated[s];                   // prepares the next letter
            if (active[s]) printf(" q%d", s);         // displays the active states
        }                                             // end of the copy
        printf(" }\n");                               // closes the set
    }                                                 // end of the reading
    return active[2];                                 // q2 active = accepted
}                                                     // end of accepts

int main(void) {                                      // start of the program
    printf("%s\n", accepts("aab") ? "yes" : "no");    // tests aab
    return 0;                                         // normal end
}                                                     // end of the program
