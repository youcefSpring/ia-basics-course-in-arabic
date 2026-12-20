#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>

/* A node of the abstract syntax tree */
typedef struct Node {
    char operator;               /* '+', '*' or 'n' for a number */
    int  value;                  /* used if operator == 'n' */
    struct Node *left, *right;   /* left and right children */
} Node;

Node *leaf(int number) {
    Node *node = malloc(sizeof(Node));
    node->operator = 'n';
    node->value = number;
    node->left = node->right = NULL;
    return node;
}

Node *binary_node(char operator, Node *left, Node *right) {
    Node *node = malloc(sizeof(Node));
    node->operator = operator;
    node->value = 0;
    node->left = left;
    node->right = right;
    return node;
}

const char *cursor;
Node *expression(void);

Node *factor(void) {  /* F.tree */
    if (*cursor == '(') {
        cursor++;
        Node *tree = expression();
        cursor++;
        return tree;
    }
    int number = 0;
    while (isdigit(*cursor)) {
        number = number * 10 + (*cursor - '0');
        cursor++;
    }
    return leaf(number);
}
Node *term(void) {
    Node *tree = factor();
    while (*cursor == '*') {
        cursor++;
        tree = binary_node('*', tree, factor());
    }
    return tree;
}
Node *expression(void) {
    Node *tree = term();
    while (*cursor == '+') {
        cursor++;
        tree = binary_node('+', tree, term());
    }
    return tree;
}

/* Indented printing: the depth is an inherited attribute */
void print_tree(Node *node, int depth) {
    for (int i = 0; i < depth; i++) printf("   ");
    if (node->operator == 'n') printf("%d\n", node->value);
    else {
        printf("%c\n", node->operator);
        print_tree(node->left, depth + 1);
        print_tree(node->right, depth + 1);
    }
}

int evaluate(Node *node) {  /* synthesized attribute val */
    if (node->operator == 'n') return node->value;
    int left_value = evaluate(node->left);
    int right_value = evaluate(node->right);
    if (node->operator == '+') return left_value + right_value;
    return left_value * right_value;
}

void free_tree(Node *node) {
    if (node == NULL) return;
    free_tree(node->left); free_tree(node->right); free(node);
}

int main(void) {
    cursor = "2+3*(4+1)";
    Node *tree = expression();
    print_tree(tree, 0);
    printf("value = %d\n", evaluate(tree));
    free_tree(tree);
    return 0;
}
