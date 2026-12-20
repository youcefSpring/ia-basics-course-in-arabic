#include <stdio.h>

void by_value(int copy)          { copy = 99; }
void by_address(int *address)    { *address = 99; }

int main(void) {
    int number1 = 1, number2 = 1;
    by_value(number1);
    by_address(&number2);
    printf("number1 = %d, number2 = %d\n", number1, number2);
    return 0;
}
