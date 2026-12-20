#include <stdio.h>

int square(int value) { return value * value; }

int main(void) {
    int   number = 5;
    char *text = "abc";
    int   array[3];

    int sum = number + text;      /* int + char* : result is char* */
    int result = square("ten");   /* argument of the wrong type */
    array = 4;                    /* an array cannot be assigned */
    number();                     /* number is not a function */
    printf("%d %d\n", sum, result);
    return 0;
}
