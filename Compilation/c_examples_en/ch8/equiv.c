#include <stdio.h>

typedef int Integer;  /* a mere synonym of int */
typedef int *IntPointer;

int main(void) {
    Integer    age = 10;
    int        copy = age;            /* accepted: Integer and int, same type */
    IntPointer copy_pointer = &copy;
    int       *int_pointer = copy_pointer;  /* accepted: same type int*  */
    printf("%d %d\n", copy, *int_pointer);
    return 0;
}
