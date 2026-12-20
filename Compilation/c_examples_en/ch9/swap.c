#include <stdio.h>

void swap(int *first, int *second) {
    int temporary = *first;
    *first = *second;
    *second = temporary;
}

int main(void) {
    int left = 3, right = 7;
    swap(&left, &right);
    printf("left = %d, right = %d\n", left, right);
    return 0;
}
