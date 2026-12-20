#include <stdio.h>
#include <stdlib.h>

typedef enum { NUM, VAR, OP } Kind;
typedef struct Node {
    Kind kind; int value; char name, operator;
    struct Node *left, *right;
} Node;

Node *num(int value) {
    Node *node = calloc(1, sizeof *node);
    node->kind = NUM; node->value = value; return node;
}
Node *var(char name) {
    Node *node = calloc(1, sizeof *node);
    node->kind = VAR; node->name = name; return node;
}
Node *operation(char operator, Node *left, Node *right) {
    Node *node = calloc(1, sizeof *node);
    node->kind = OP; node->operator = operator;
    node->left = left; node->right = right;
    return node;
}

void print_tree(Node *node) {
    if (node->kind == NUM)      printf("%d", node->value);
    else if (node->kind == VAR) printf("%c", node->name);
    else {
        printf("("); print_tree(node->left);
        printf(" %c ", node->operator);
        print_tree(node->right); printf(")");
    }
}

/* Constant folding: if both children are numbers, compute */
Node *fold(Node *node) {
    if (node->kind != OP) return node;
    node->left = fold(node->left);
    node->right = fold(node->right);
    Node *left = node->left, *right = node->right;
    if (left->kind == NUM && right->kind == NUM) {
        int left_value = left->value, right_value = right->value;
        int result = node->operator == '+' ? left_value + right_value
                   : node->operator == '-' ? left_value - right_value
                   :                         left_value * right_value;
        return num(result);
    }
    /* algebraic simplifications: x * 1 = x, x + 0 = x */
    int right_is_one  = right->kind == NUM && right->value == 1;
    int right_is_zero = right->kind == NUM && right->value == 0;
    if (node->operator == '*' && right_is_one)  return left;
    if (node->operator == '+' && right_is_zero) return left;
    return node;
}

int main(void) {
    /* x * (2 + 3) + (4 - 4) * 7   then   y * (5 - 4) */
    Node *left_part  = operation('*', var('x'), operation('+', num(2), num(3)));
    Node *right_part = operation('*', operation('-', num(4), num(4)), num(7));
    Node *first_expr = operation('+', left_part, right_part);
    Node *second_expr = operation('*', var('y'), operation('-', num(5), num(4)));
    print_tree(first_expr);  printf("   becomes   ");
    print_tree(fold(first_expr));  printf("\n");
    print_tree(second_expr); printf("   becomes   ");
    print_tree(fold(second_expr)); printf("\n");
    return 0;
}
