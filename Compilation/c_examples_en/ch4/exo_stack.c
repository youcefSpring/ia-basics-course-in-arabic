#include <stdio.h>
#include <string.h>

/* Returns -1 if everything is balanced, otherwise the error position */
int balanced(const char *text) {
    char stack[100];
    int top = 0;                                /* number of elements */
    for (int position = 0; text[position] != '\0'; position++) {
        char character = text[position];
        if (character == '(' || character == '[' || character == '{')
            stack[top++] = character;           /* push */
        else if (character == ')' || character == ']' || character == '}') {
            if (top == 0) return position;      /* lonely closing */
            char opening = stack[--top];        /* pop */
            if ((character == ')' && opening != '(') ||
                (character == ']' && opening != '[') ||
                (character == '}' && opening != '{'))
                return position;                /* wrong pair */
        }
    }
    /* an opening never closed: error at the end of the text */
    return top == 0 ? -1 : (int) strlen(text);
}

int main(void) {
    const char *tests[] = { "marks[(i+1)*2]", "{ show(mark); }",
                            "(price+tax))", "([)]", "((total)" };
    for (int test_number = 0; test_number < 5; test_number++) {
        int error_position = balanced(tests[test_number]);
        if (error_position < 0)
            printf("%-20s -> correct\n", tests[test_number]);
        else
            printf("%-20s -> error at position %d\n",
                   tests[test_number], error_position);
    }
    return 0;
}
