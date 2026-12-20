#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ===== 1. The instruction set of the stack machine ===== */
typedef enum { PUSH, LOAD, STORE, ADD, SUB, MUL, LT, JZ, JMP, HALT } Opcode;
const char *mnemonics[] = { "PUSH", "LOAD", "STORE", "ADD", "SUB", "MUL",
                            "LT", "JZ", "JMP", "HALT" };

typedef struct { Opcode opcode; int argument; } Instruction;

Instruction program[200];
int instruction_count = 0;

int emit(Opcode opcode, int argument) {   /* returns the index of the instruction */
    program[instruction_count].opcode = opcode;
    program[instruction_count].argument = argument;
    return instruction_count++;
}

/* ===== 2. The variable table: name -> memory slot ===== */
const char *variable_names[26];
int variable_count = 0;

int slot_of(const char *name) {
    for (int index = 0; index < variable_count; index++)
        if (strcmp(variable_names[index], name) == 0) return index;
    variable_names[variable_count] = name;
    return variable_count++;
}

/* ===== 3. A small AST ===== */
typedef enum { NUM, VAR, OP, ASSIGN, WHILE, SEQ } Kind;
typedef struct Node {
    Kind kind; int value; const char *name; char operator;
    struct Node *left, *right;
} Node;

Node *create(Kind kind, int value, const char *name, char operator,
             Node *left, Node *right) {
    Node *node = malloc(sizeof(Node));
    node->kind = kind; node->value = value; node->name = name;
    node->operator = operator; node->left = left; node->right = right;
    return node;
}
#define NUMBER(v)              create(NUM, v, NULL, 0, NULL, NULL)
#define VARIABLE(name)         create(VAR, 0, name, 0, NULL, NULL)
#define OPERATION(op, l, r)    create(OP, 0, NULL, op, l, r)
#define ASSIGN_TO(name, e)     create(ASSIGN, 0, name, 0, NULL, e)
#define WHILE_LOOP(c, body)    create(WHILE, 0, NULL, 0, c, body)
#define SEQUENCE(i1, i2)       create(SEQ, 0, NULL, 0, i1, i2)

/* ===== 4. The generator: AST -> stack machine code ===== */
void generate(Node *node) {
    switch (node->kind) {
    case NUM: emit(PUSH, node->value); break;
    case VAR: emit(LOAD, slot_of(node->name)); break;
    case OP:
        generate(node->left);                /* both operands on the stack */
        generate(node->right);
        emit(node->operator == '+' ? ADD : node->operator == '-' ? SUB :
             node->operator == '*' ? MUL : LT, 0);
        break;
    case ASSIGN: generate(node->right); emit(STORE, slot_of(node->name)); break;
    case SEQ: generate(node->left); generate(node->right); break;
    case WHILE: {
        int loop_start = instruction_count;
        generate(node->left);
        int jump = emit(JZ, -1);             /* target still unknown */
        generate(node->right);
        emit(JMP, loop_start);
        program[jump].argument = instruction_count;   /* backpatching */
        break;
    }
    }
}

/* ===== 5. The interpreter of the machine ===== */
void execute(int *memory) {
    int stack[100], top = 0, next_instruction = 0;
    for (;;) {
        Instruction instr = program[next_instruction++];
        switch (instr.opcode) {
        case PUSH:  stack[top++] = instr.argument; break;
        case LOAD:  stack[top++] = memory[instr.argument]; break;
        case STORE: memory[instr.argument] = stack[--top]; break;
        case ADD:   top--; stack[top-1] = stack[top-1] + stack[top]; break;
        case SUB:   top--; stack[top-1] = stack[top-1] - stack[top]; break;
        case MUL:   top--; stack[top-1] = stack[top-1] * stack[top]; break;
        case LT:    top--; stack[top-1] = stack[top-1] < stack[top]; break;
        case JZ:    if (stack[--top] == 0) next_instruction = instr.argument; break;
        case JMP:   next_instruction = instr.argument; break;
        case HALT:  return;
        }
    }
}

void list_program(void) {
    for (int index = 0; index < instruction_count; index++) {
        Instruction instr = program[index];
        printf("%2d  %-5s", index, mnemonics[instr.opcode]);
        if (instr.opcode == LOAD || instr.opcode == STORE)
            printf(" %s", variable_names[instr.argument]);
        else if (instr.opcode == PUSH || instr.opcode == JZ || instr.opcode == JMP)
            printf(" %d", instr.argument);
        printf("\n");
    }
}

int main(void) {
    /* sum = 0; i = 1; while (i < 6) { sum = sum + i * i; i = i + 1; } */
    Node *square = OPERATION('*', VARIABLE("i"), VARIABLE("i"));
    Node *loop_body =
        SEQUENCE(ASSIGN_TO("sum", OPERATION('+', VARIABLE("sum"), square)),
                 ASSIGN_TO("i", OPERATION('+', VARIABLE("i"), NUMBER(1))));
    Node *source =
        SEQUENCE(ASSIGN_TO("sum", NUMBER(0)),
        SEQUENCE(ASSIGN_TO("i", NUMBER(1)),
                 WHILE_LOOP(OPERATION('<', VARIABLE("i"), NUMBER(6)), loop_body)));
    generate(source);
    emit(HALT, 0);
    list_program();

    int memory[26] = {0};
    execute(memory);
    printf("sum = %d\n", memory[slot_of("sum")]);
    return 0;
}
