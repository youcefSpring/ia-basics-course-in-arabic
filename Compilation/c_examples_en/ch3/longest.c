#include <stdio.h>
#include <ctype.h>

/* Longest number prefix of text: digit+ ('.' digit+)?
   Returns the length of the recognised lexeme (0 if none). */
int longest_number(const char *text) {
    int position = 0, last_accepted = 0, state = 0;
    while (text[position] != '\0') {
        char character = text[position];
        if      (state == 0 && isdigit(character)) state = 1;
        else if (state == 1 && isdigit(character)) state = 1;
        else if (state == 1 && character == '.')   state = 2;
        else if (state == 2 && isdigit(character)) state = 3;
        else if (state == 3 && isdigit(character)) state = 3;
        else break;                          /* no more transition */
        position++;
        if (state == 1 || state == 3) last_accepted = position;
    }
    return last_accepted;
}

int main(void) {
    const char *tests[] = { "3.14+rate", "12.;", "007)", "price1" };
    for (int test_number = 0; test_number < 4; test_number++)
        printf("%-10s -> lexeme of length %d\n", tests[test_number],
               longest_number(tests[test_number]));
    return 0;
}
