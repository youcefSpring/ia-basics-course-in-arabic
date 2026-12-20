#include <stdio.h>
#include <ctype.h>
#include <stdlib.h>

const char *cursor;

void error(void) { printf("\nsyntax error\n"); exit(1); }

/* term -> digit   { print(digit) } */
void term(void) {
    if (isdigit(*cursor)) { putchar(*cursor); cursor++; }
    else error();
}

/* expr -> term rest
   rest -> + term { print('+') } rest
         | - term { print('-') } rest
         | epsilon                          */
void expr(void) {
    term();
    while (*cursor == '+' || *cursor == '-') {
        char operator = *cursor;
        cursor++;
        term();
        putchar(operator);  /* semantic action AFTER the 2nd term */
    }
}

int main(void) {
    const char *examples[] = { "9-5+2", "1+2+3", "8", "4-1-1" };
    for (int i = 0; i < 4; i++) {
        cursor = examples[i];
        printf("%-7s -> ", examples[i]);
        expr();
        if (*cursor != '\0') error();
        printf("\n");
    }
    return 0;
}
