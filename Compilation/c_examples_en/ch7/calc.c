#include <stdio.h>
#include <ctype.h>
#include <stdlib.h>

const char *cursor;  /* cursor on the current character */

int expression(void);  /* forward declaration (recursion) */

/* F -> ( E ) | nb     ;   F.val = E.val  or  nb.value */
int factor(void) {
    if (*cursor == '(') {
        cursor++;  /* consume '(' */
        int value = expression();
        if (*cursor != ')') { printf("error : ')' expected\n"); exit(1); }
        cursor++;  /* consume ')' */
        return value;
    }
    if (isdigit(*cursor)) {
        int value = 0;
        while (isdigit(*cursor)) {
            value = value * 10 + (*cursor - '0');
            cursor++;
        }
        return value;  /* synthesized attribute of the number */
    }
    printf("error : unexpected character '%c'\n", *cursor);
    exit(1);
}

/* T -> F { * F }      ;   T.val = product of the F.val */
int term(void) {
    int value = factor();
    while (*cursor == '*') { cursor++; value = value * factor(); }
    return value;
}

/* E -> T { + T }      ;   E.val = sum of the T.val */
int expression(void) {
    int value = term();
    while (*cursor == '+') { cursor++; value = value + term(); }
    return value;
}

int main(void) {
    const char *examples[] = { "2+3*4", "(2+3)*4", "7", "10*(1+2)*3" };
    for (int i = 0; i < 4; i++) {
        cursor = examples[i];
        printf("%-12s = %d\n", examples[i], expression());
    }
    return 0;
}
