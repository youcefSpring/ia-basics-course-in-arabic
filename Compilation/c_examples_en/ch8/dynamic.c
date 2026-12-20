#include <stdio.h>

/* A value that carries its type with it: a "tagged union" */
typedef enum { INTEGER, STRING } Tag;
typedef struct {
    Tag tag;  /* the type, known only at run time */
    union { int integer; const char *string; } content;
} Value;

/* "dynamic" addition: the type test happens DURING execution */
void add(Value left, Value right) {
    if (left.tag == INTEGER && right.tag == INTEGER)
        printf("result : %d\n", left.content.integer + right.content.integer);
    else
        printf("run-time type error : + expects two integers\n");
}

int main(void) {
    Value number = { INTEGER, { .integer = 5 } };
    Value other_number = { INTEGER, { .integer = 1 } };
    Value text = { STRING, { .string = "a" } };
    add(number, other_number);
    add(number, text);
    number = text;  /* number "changes type": allowed */
    printf("number is now a %s\n",
           number.tag == STRING ? "string" : "integer");
    return 0;
}
