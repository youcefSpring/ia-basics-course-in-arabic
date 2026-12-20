#include <stdio.h>
#include <string.h>

/* result = operand1 operator operand2  (three-address code) */
typedef struct {
    char result[4], operand1[4];
    char operator;
    char operand2[4];
} Quadruple;

const char *mnemonic(char operator) {
    return operator == '+' ? "ADD" : operator == '-' ? "SUB" : "MUL";
}

/* ---- Version 1: naive, everything goes through memory ---- */
void generate_naive(Quadruple *code, int quad_count) {
    for (int index = 0; index < quad_count; index++) {
        printf("    LD  R1, %s\n", code[index].operand1);
        printf("    LD  R2, %s\n", code[index].operand2);
        printf("    %s R1, R1, R2\n", mnemonic(code[index].operator));
        printf("    ST  %s, R1\n", code[index].result);
    }
}

/* ---- Version 2: register descriptor ---- */
#define REGISTER_COUNT 8
char register_content[REGISTER_COUNT + 1][4];  /* name of the value held in Rr */
int  next_free_register = 1;        /* next free register (no spilling here) */

int register_holding(const char *name) {      /* does some Rr already hold name? */
    for (int reg = 1; reg < next_free_register; reg++)
        if (strcmp(register_content[reg], name) == 0) return reg;
    return 0;
}

int register_for(const char *name) {          /* find or load name */
    int reg = register_holding(name);
    if (reg == 0) {
        reg = next_free_register++;
        printf("    LD  R%d, %s\n", reg, name);
        strcpy(register_content[reg], name);
    }
    return reg;
}

void generate_with_descriptor(Quadruple *code, int quad_count) {
    for (int index = 0; index < quad_count; index++) {
        int operand1_reg = register_for(code[index].operand1);
        int operand2_reg = register_for(code[index].operand2);
        int result_reg = next_free_register++;
        printf("    %s R%d, R%d, R%d\n", mnemonic(code[index].operator),
               result_reg, operand1_reg, operand2_reg);
        strcpy(register_content[result_reg], code[index].result);
        if (code[index].result[0] != 't')   /* a real variable: store it */
            printf("    ST  %s, R%d\n", code[index].result, result_reg);
    }
}

int main(void) {
    /* d = (a - b) + (a - c) + (a - c) */
    Quadruple code[] = {
        {"t1", "a",  '-', "b"},
        {"t2", "a",  '-', "c"},
        {"t3", "t1", '+', "t2"},
        {"d",  "t3", '+', "t2"},
    };
    printf("naive:\n");            generate_naive(code, 4);
    printf("with descriptor:\n");  generate_with_descriptor(code, 4);
    return 0;
}
