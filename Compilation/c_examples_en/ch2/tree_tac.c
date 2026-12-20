#include <stdio.h>
#include <stdlib.h>

/* A node of the abstract syntax tree */
typedef struct Node {
    char operator_symbol;    /* '+', '*', '=' or 0 for a leaf */
    const char *name;        /* name of the leaf (variable or number) */
    struct Node *left, *right; /* left and right children */
} Node;

Node *leaf(const char *name) {
    Node *node = malloc(sizeof(Node));
    node->operator_symbol = 0; node->name = name;
    node->left = node->right = NULL;
    return node;
}

Node *binary(char operator_symbol, Node *left, Node *right) {
    Node *node = malloc(sizeof(Node));
    node->operator_symbol = operator_symbol; node->name = NULL;
    node->left = left;                       node->right = right;
    return node;
}

int temp_count = 0;          /* to build t1, t2, ... */

/* Generates the three-address code of the subtree node.
   The name that holds the result is copied into result. */
void generate(Node *node, char *result) {
    if (node->operator_symbol == 0) {  /* leaf: nothing to compute */
        sprintf(result, "%s", node->name);
        return;
    }
    char left_name[16], right_name[16];
    generate(node->left, left_name);
    generate(node->right, right_name);
    temp_count++;
    printf("t%d = %s %c %s\n", temp_count,
           left_name, node->operator_symbol, right_name);
    sprintf(result, "t%d", temp_count);
}

int main(void) {
    /* position = initial + rate * 60 */
    Node *right_side = binary('+', leaf("initial"),
                          binary('*', leaf("rate"), leaf("60.0")));
    char result[16];
    generate(right_side, result);
    printf("position = %s\n", result);
    return 0;
}
