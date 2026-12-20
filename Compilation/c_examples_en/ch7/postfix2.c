#include <stdio.h>
#include <ctype.h>

const char *cursor;
void expr(void);

void factor(void) {
    if (*cursor == '(') { cursor++; expr(); cursor++; }  /* ( expr ) */
    else { putchar(*cursor); cursor++; }                 /* digit */
}
void term(void) {
    factor();
    while (*cursor == '*' || *cursor == '/') {
        char operator = *cursor++;
        factor();
        putchar(operator);
    }
}
void expr(void) {
    term();
    while (*cursor == '+' || *cursor == '-') {
        char operator = *cursor++;
        term();
        putchar(operator);
    }
}

int main(void) {
    const char *examples[] = { "2+3*4", "(2+3)*4", "9-8/2*3" };
    for (int i = 0; i < 3; i++) {
        cursor = examples[i];
        printf("%-8s -> ", examples[i]);
        expr();
        printf("\n");
    }
    return 0;
}
