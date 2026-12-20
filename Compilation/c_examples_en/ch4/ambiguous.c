#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    char operator_symbol;     /* '+', '*', '-' or 0 for a number */
    int  value;
    struct Node *left, *right;
} Node;

Node *number(int value) {
    Node *node = malloc(sizeof(Node));
    node->operator_symbol = 0; node->value = value;
    node->left = node->right = NULL;
    return node;
}
Node *operation(char operator_symbol, Node *left, Node *right) {
    Node *node = malloc(sizeof(Node));
    node->operator_symbol = operator_symbol; node->value = 0;
    node->left = left;                       node->right = right;
    return node;
}

/* The meaning of a tree: evaluate the children, then the node */
int evaluate(Node *node) {
    switch (node->operator_symbol) {
        case '+': return evaluate(node->left) + evaluate(node->right);
        case '-': return evaluate(node->left) - evaluate(node->right);
        case '*': return evaluate(node->left) * evaluate(node->right);
        default:  return node->value;
    }
}

int main(void) {
    /* two trees for the same word 2 + 3 * 4 */
    /* tree 1: + at the root; tree 2: * at the root */
    Node *tree1 = operation('+', number(2), operation('*', number(3), number(4)));
    Node *tree2 = operation('*', operation('+', number(2), number(3)), number(4));
    printf("tree 1 : 2 + 3 * 4 = %d\n", evaluate(tree1));
    printf("tree 2 : 2 + 3 * 4 = %d\n", evaluate(tree2));
    /* two trees for 8 - 4 - 2: left associative, then right */
    Node *tree3 = operation('-', operation('-', number(8), number(4)), number(2));
    Node *tree4 = operation('-', number(8), operation('-', number(4), number(2)));
    printf("tree 3 : 8 - 4 - 2 = %d\n", evaluate(tree3));
    printf("tree 4 : 8 - 4 - 2 = %d\n", evaluate(tree4));
    printf("C computes: 2 + 3 * 4 = %d and 8 - 4 - 2 = %d\n", 2 + 3 * 4, 8 - 4 - 2);
    return 0;
}
