#include <stdio.h>                                    // printf

int main(void) {                                      // start of the program
    char tape[] = "__1011__";                         // the tape, _ = blank cell
    int head = 2;                                     // the head is on the first 1
    int state = 0;                                    // initial state q0
    while (state != 2) {                              // 2 = final state qf
        char symbol = tape[head];                     // reads the cell under the head
        printf("q%d  %s  cell %d\n", state, tape, head);  // shows the configuration
        if (state == 0) {                             // q0: go to the end of the number
            if (symbol == '_') {                      // we have passed the number
                state = 1;                            // goes to q1
                head--;                               // back to the left
            } else {                                  // a digit
                head++;                               // continues to the right
            }                                         // end of q0
        } else if (symbol == '1') {                   // q1: 1 + 1 = 10
            tape[head] = '0';                         // writes 0
            head--;                                   // the carry goes left
        } else {                                      // q1: we read 0 or a blank
            tape[head] = '1';                         // puts the carry
            state = 2;                                // it is finished
        }                                             // end of q1
    }                                                 // end of the computation
    printf("qf  %s\n", tape);                         // displays the result
    return 0;                                         // normal end
}                                                     // end of the program
