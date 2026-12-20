#include <stdio.h>
#include <ctype.h>

/* Recognises a number: digit+ ( '.' digit+ )?
   States: 0 = start, 1 = integer part, 2 = point read, 3 = decimal part */
int is_number(const char *word) {
    int state = 0;
    for (int position = 0; word[position] != '\0'; position++) {
        char character = word[position];
        switch (state) {
            case 0:
                if (isdigit(character)) state = 1;
                else return 0;                  /* no transition: reject */
                break;
            case 1:
                if (isdigit(character)) state = 1;
                else if (character == '.') state = 2;
                else return 0;
                break;
            case 2:
                if (isdigit(character)) state = 3;
                else return 0;
                break;
            case 3:
                if (isdigit(character)) state = 3;
                else return 0;
                break;
        }
    }
    return state == 1 || state == 3;            /* accepting states */
}

int main(void) {
    const char *tests[] = { "42", "3.14", "7.", ".5", "12a", "2026" };
    for (int test_number = 0; test_number < 6; test_number++)
        printf("%-5s -> %s\n", tests[test_number],
               is_number(tests[test_number]) ? "accepted" : "rejected");
    return 0;
}
