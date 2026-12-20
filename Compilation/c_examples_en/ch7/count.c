#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    char operator;
    int  value;
    struct Node *left, *right;
} Node;

Node *new_node(char operator, int number, Node *left, Node *right) {
    Node *node = malloc(sizeof(Node));
    node->operator = operator;
    node->value = number;
    node->left = left;
    node->right = right;
    return node;
}

/* leaves = 1 for a leaf, sum over the children otherwise */
int leaves(Node *node) {
    if (node->operator == 'n') return 1;
    return leaves(node->left) + leaves(node->right);
}
/* height = 0 for a leaf, 1 + max of the children otherwise */
int height(Node *node) {
    if (node->operator == 'n') return 0;
    int left_height = height(node->left);
    int right_height = height(node->right);
    if (left_height > right_height) return 1 + left_height;
    return 1 + right_height;
}

int main(void) {
    /* tree of 2+3*(4+1) built by hand */
    Node *four_plus_one = new_node('+', 0, new_node('n', 4, NULL, NULL),
                                         new_node('n', 1, NULL, NULL));
    Node *product = new_node('*', 0, new_node('n', 3, NULL, NULL),
                                   four_plus_one);
    Node *tree = new_node('+', 0, new_node('n', 2, NULL, NULL), product);
    printf("leaves = %d, height = %d\n", leaves(tree), height(tree));
    return 0;
}
