#include <stdio.h>
#include <ctype.h>

/* State 0: start; state 1: a valid identifier has been read */
int is_identifier(const char *word) {
    int state = 0;
    for (int position = 0; word[position] != '\0'; position++) {
        char character = word[position];
        switch (state) {
            case 0:
                if (isalpha(character) || character == '_') state = 1;
                else return 0;
                break;
            case 1:
                if (isalnum(character) || character == '_') state = 1;
                else return 0;
                break;
        }
    }
    return state == 1;
}

int main(void) {
    const char *tests[] = { "price1", "_total", "2price",
                            "word_count", "price-tax", "" };
    for (int test_number = 0; test_number < 6; test_number++)
        printf("\"%s\" -> %s\n", tests[test_number],
               is_identifier(tests[test_number]) ? "id" : "no");
    return 0;
}
