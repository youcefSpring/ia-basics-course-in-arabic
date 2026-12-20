#include <stdio.h>

/* C11 : _Generic picks an expression according to the TYPE of value */
#define type_name(value) _Generic((value), \
    int: "int", double: "double", char *: "char*", default: "other")

int main(void) {
    printf("%s\n", type_name(42));
    printf("%s\n", type_name(4.2));
    printf("%s\n", type_name("42"));
    printf("%s\n", type_name('4'));
    return 0;
}
