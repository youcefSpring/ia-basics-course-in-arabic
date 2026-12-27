#include <stdio.h>                                    // printf
#define STATES 5                                      // states 0 to 4

int next[STATES][2] = {{1,2}, {1,3}, {1,2}, {1,4}, {1,2}};  // the table
int group[STATES] = {0, 0, 0, 0, 1};                  // 1 = final state

int same(int one, int two) {                          // do they stay together?
    return group[one] == group[two]                   // same group now
        && group[next[one][0]] == group[next[two][0]]  // same group after a
        && group[next[one][1]] == group[next[two][1]];  // same group after b
}                                                     // end of same

int main(void) {                                      // start of the program
    int before = 0, number = 2;                       // number of groups
    while (number != before) {                        // while it changes
        int updated[STATES];                          // the next groups
        for (int s = 0; s < STATES; s++)              // displays each state
            printf("%d:G%d  ", s, group[s]);          // state: its group
        printf("\n");                                 // end of the line
        before = number;                              // keeps the old number
        number = 0;                                   // we count again
        for (int s = 0; s < STATES; s++) {            // puts each state in a group
            int model = 0;                            // looks for a similar state
            while (!same(s, model)) model++;          // at worst: itself
            updated[s] = (model < s) ? updated[model] : number++;  // its group
        }                                             // end of the grouping
        for (int s = 0; s < STATES; s++) group[s] = updated[s];  // copy
    }                                                 // end of the loop
    printf("%d states are enough\n", number);         // the result
    return 0;                                         // normal end
}                                                     // end of the program
