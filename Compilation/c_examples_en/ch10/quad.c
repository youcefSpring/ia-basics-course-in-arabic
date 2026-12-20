#include <stdio.h>

/* A quadruple: (operator, argument1, argument2, result) */
typedef struct {
    char operator_name[8];
    char argument1[8], argument2[8], result[8];
} Quadruple;

Quadruple code[100];
int quad_count = 0;

void emit(const char *operator_name, const char *argument1,
          const char *argument2, const char *result) {
    snprintf(code[quad_count].operator_name, 8, "%s", operator_name);
    snprintf(code[quad_count].argument1, 8, "%s", argument1);
    snprintf(code[quad_count].argument2, 8, "%s", argument2);
    snprintf(code[quad_count].result,    8, "%s", result);
    quad_count++;
}

int main(void) {
    /* a = b * -c + b * -c */
    emit("minus", "c",  "",   "t1");
    emit("*",     "b",  "t1", "t2");
    emit("minus", "c",  "",   "t3");
    emit("*",     "b",  "t3", "t4");
    emit("+",     "t2", "t4", "t5");
    emit("=",     "t5", "",   "a");

    printf("     %-6s %-5s %-5s %-5s\n", "op", "arg1", "arg2", "res");
    for (int index = 0; index < quad_count; index++)
        printf("(%d)  %-6s %-5s %-5s %-5s\n", index, code[index].operator_name,
               code[index].argument1, code[index].argument2, code[index].result);
    return 0;
}
