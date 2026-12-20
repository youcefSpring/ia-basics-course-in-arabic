#include <stdio.h>
#define NUMBER 5

int square(int value) {
    return value * value;
}

int main(void) {
    int result = square(NUMBER);
    printf("%d\n", result);
    return 0;
}
