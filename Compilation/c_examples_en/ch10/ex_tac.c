#include <stdio.h>
#include <stdlib.h>

/* ---------- The abstract syntax tree (AST) ---------- */
typedef enum { NUM, VAR, OP, ASSIGN, IF, WHILE, SEQ } Kind;

typedef struct Node {
    Kind kind;
    int value;                    /* NUM                          */
    const char *name;             /* VAR, ASSIGN: variable name   */
    char operator;                /* OP: '+', '-', '*', '<', '>'  */
    struct Node *left, *right;
    struct Node *else_branch;     /* IF: else branch (or NULL)    */
} Node;

Node *new_node(Kind kind) {
    Node *node = calloc(1, sizeof(Node));
    node->kind = kind;
    return node;
}
Node *num(int value) {
    Node *node = new_node(NUM); node->value = value; return node;
}
Node *var(const char *name) {
    Node *node = new_node(VAR); node->name = name; return node;
}
Node *operation(char operator, Node *left, Node *right) {
    Node *node = new_node(OP);
    node->operator = operator; node->left = left; node->right = right;
    return node;
}
Node *assignment(const char *name, Node *expression) {
    Node *node = new_node(ASSIGN); node->name = name; node->right = expression;
    return node;
}
Node *if_then_else(Node *condition, Node *then_branch, Node *else_branch) {
    Node *node = new_node(IF);
    node->left = condition;
    node->right = then_branch;
    node->else_branch = else_branch;
    return node;
}
Node *while_loop(Node *condition, Node *body) {
    Node *node = new_node(WHILE); node->left = condition; node->right = body;
    return node;
}
Node *sequence(Node *first, Node *second) {
    Node *node = new_node(SEQ); node->left = first; node->right = second;
    return node;
}

/* ---------- Generating three-address code ---------- */
int temp_count = 0, label_count = 0;

/* newtemp: makes a new name t1, t2, ... */
void newtemp(char *name) { sprintf(name, "t%d", ++temp_count); }
/* newlabel: makes a new label L1, L2, ... */
int newlabel(void) { return ++label_count; }

/* gen_expr writes into 'result' the name that holds the value of expr */
void gen_expr(Node *expr, char *result) {
    char left_name[16], right_name[16];
    switch (expr->kind) {
    case NUM: sprintf(result, "%d", expr->value); break;
    case VAR: sprintf(result, "%s", expr->name);  break;
    case OP:
        gen_expr(expr->left, left_name);
        gen_expr(expr->right, right_name);
        newtemp(result);
        printf("    %s = %s %c %s\n", result, left_name, expr->operator, right_name);
        break;
    default: break;
    }
}

void gen_instr(Node *instr) {
    char value_name[16];
    switch (instr->kind) {
    case ASSIGN:
        gen_expr(instr->right, value_name);
        printf("    %s = %s\n", instr->name, value_name);
        break;
    case SEQ:
        gen_instr(instr->left);
        gen_instr(instr->right);
        break;
    case IF: {
        int else_label = newlabel(), end_label = newlabel();
        gen_expr(instr->left, value_name);
        printf("    ifFalse %s goto L%d\n", value_name, else_label);
        gen_instr(instr->right);
        printf("    goto L%d\n", end_label);
        printf("L%d:\n", else_label);
        if (instr->else_branch) gen_instr(instr->else_branch);
        printf("L%d:\n", end_label);
        break;
    }
    case WHILE: {
        int start_label = newlabel(), end_label = newlabel();
        printf("L%d:\n", start_label);
        gen_expr(instr->left, value_name);
        printf("    ifFalse %s goto L%d\n", value_name, end_label);
        gen_instr(instr->right);
        printf("    goto L%d\n", start_label);
        printf("L%d:\n", end_label);
        break;
    }
    default: break;
    }
}

int main(void) {
    /* a = (b + c) * (b - d); */
    gen_instr(assignment("a", operation('*', operation('+', var("b"), var("c")),
                                             operation('-', var("b"), var("d")))));
    printf("----\n");
    temp_count = 0; label_count = 0;
    /* while (i < n) {
           if (i > 5) sum = sum - i; else sum = sum + i;
           i = i + 1;
       }                                                           */
    Node *test = if_then_else(operation('>', var("i"), num(5)),
                    assignment("sum", operation('-', var("sum"), var("i"))),
                    assignment("sum", operation('+', var("sum"), var("i"))));
    Node *step = assignment("i", operation('+', var("i"), num(1)));
    Node *loop_body = sequence(test, step);
    gen_instr(while_loop(operation('<', var("i"), var("n")), loop_body));
    return 0;
}
