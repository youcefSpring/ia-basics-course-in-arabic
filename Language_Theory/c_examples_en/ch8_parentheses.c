#include <stdio.h>                                    // printf

int check(const char *word) {                         // 1 = well closed, 0 = error
    char stack[100];                                  // the stack (100 cells)
    int height = 0;                                   // 0 = empty stack
    for (int i = 0; word[i] != '\0'; i++) {           // reads each character
        char symbol = word[i];                        // the character read
        if (symbol == '(' || symbol == '{') {         // an opening symbol
            if (height == 100) return 0;              // stack full: we stop
            stack[height++] = symbol;                 // PUSH
        } else {                                      // a closing symbol
            if (height == 0) return 0;                // nothing to close: error
            char opening = stack[--height];           // POP
            if (symbol == ')' && opening != '(') return 0;  // wrong pair
            if (symbol == '}' && opening != '{') return 0;  // wrong pair
        }                                             // end of the choice
    }                                                 // end of the reading
    return height == 0;                               // accepted if the stack is empty
}                                                     // end of check

int main(void) {                                      // start of the program
    const char *words[] = {"{()}", "(()", "({)}", "())"};  // the words to test
    for (int i = 0; i < 4; i++)                       // for each word
        printf("%-5s %s\n", words[i],                 // displays the word
               check(words[i]) ? "yes" : "no");       // and the answer
    return 0;                                         // normal end
}                                                     // end of the program
