#include <stdio.h>

int fact(int number) {
    int result;
    printf("start fact(%d), number is at address %p\n", number, (void *)&number);
    if (number <= 1) result = 1;
    else             result = number * fact(number - 1);
    printf("end   fact(%d) = %d\n", number, result);
    return result;
}

int main(void) {
    printf("result : %d\n", fact(3));
    return 0;
}
