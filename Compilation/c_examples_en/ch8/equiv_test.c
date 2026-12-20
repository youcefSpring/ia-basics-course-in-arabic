#include <stdio.h>
#include "typeexpr.h"
#include "equivalent.inc"
int main(void) {
    TypeExpr int_type = {INT, 0, 0, 0}, char_type = {CHAR, 0, 0, 0};
    TypeExpr ptr_int = {POINTER, 0, &int_type, 0}, ptr_int2 = {POINTER, 0, &int_type, 0};
    TypeExpr ptr_char = {POINTER, 0, &char_type, 0};
    TypeExpr arr10 = {ARRAY, 10, &int_type, 0}, arr5 = {ARRAY, 5, &int_type, 0};
    TypeExpr fun1 = {FUNCTION, 0, &int_type, &ptr_char}, fun2 = {FUNCTION, 0, &int_type, &ptr_char};
    printf("%d %d %d %d\n", equivalent(&ptr_int, &ptr_int2), equivalent(&ptr_int, &ptr_char),
           equivalent(&arr10, &arr5), equivalent(&fun1, &fun2));
    return 0;
}
