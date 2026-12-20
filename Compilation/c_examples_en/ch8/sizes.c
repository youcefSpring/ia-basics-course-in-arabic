#include <stdio.h>

struct Student {
    char  name[20];
    int   age;
    float average;
};

int next(int value) { return value + 1; }

int main(void) {
    int    array[10];
    int   *pointer = array;
    int  (*next_pointer)(int) = next;  /* pointer to a function int -> int */
    printf("char      : %zu byte\n", sizeof(char));
    printf("int       : %zu bytes\n", sizeof(int));
    printf("double    : %zu bytes\n", sizeof(double));
    printf("int[10]   : %zu bytes\n", sizeof(array));
    printf("int*      : %zu bytes\n", sizeof(pointer));
    printf("Student   : %zu bytes\n", sizeof(struct Student));
    printf("next(4)   : %d\n", next_pointer(4));
    return 0;
}
