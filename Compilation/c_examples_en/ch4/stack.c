#include <stdio.h>

/* Checks that ( ) [ ] { } are well balanced, with a stack */
int balanced(const char *text) {
    char stack[100];
    int top = 0;                                /* number of elements */
    for (int position = 0; text[position] != '\0'; position++) {
        char character = text[position];
        if (character == '(' || character == '[' || character == '{')
            stack[top++] = character;           /* push */
        else if (character == ')' || character == ']' || character == '}') {
            if (top == 0) return 0;             /* closing with no opening */
            char opening = stack[--top];        /* pop */
            if ((character == ')' && opening != '(') ||
                (character == ']' && opening != '[') ||
                (character == '}' && opening != '{'))
                return 0;                       /* wrong pair */
        }
    }
    return top == 0;                            /* everything closed? */
}

int main(void) {
    const char *tests[] = { "marks[(i+1)*2]", "{ show(mark); }",
                            "(price+tax))", "([)]", "((total)" };
    for (int test_number = 0; test_number < 5; test_number++)
        printf("%-20s -> %s\n", tests[test_number],
               balanced(tests[test_number]) ? "correct" : "incorrect");
    return 0;
}
