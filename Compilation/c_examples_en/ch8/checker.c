#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ---------- 1. The types of the mini-language ---------- */
typedef enum { T_INT, T_FLOAT, T_BOOL, T_ERROR } Type;
const char *type_name[] = { "int", "float", "bool", "ERROR" };

/* ---------- 2. The symbol table ---------- */
typedef struct { char name[16]; Type type; } Symbol;
Symbol table[50];
int symbol_count = 0;

void declare(const char *name, Type type) {
    strcpy(table[symbol_count].name, name);
    table[symbol_count].type = type;
    symbol_count++;
}

/* returns 1 and stores the type in *type if the name is declared, 0 otherwise */
int lookup(const char *name, Type *type) {
    for (int i = 0; i < symbol_count; i++)
        if (strcmp(table[i].name, name) == 0) { *type = table[i].type; return 1; }
    return 0;
}

/* ---------- 3. The abstract syntax tree of expressions ---------- */
typedef enum { CST_INT, CST_FLOAT, CST_BOOL, VAR, OP } Kind;
typedef struct Node {
    Kind kind;
    char text[16];  /* number, variable name or operator */
    struct Node *left, *right;
} Node;

Node *new_node(Kind kind, const char *text, Node *left, Node *right) {
    Node *node = malloc(sizeof(Node));
    node->kind = kind;
    strcpy(node->text, text);
    node->left = left;
    node->right = right;
    return node;
}
#define INTEGER(text) new_node(CST_INT,   text, NULL, NULL)
#define REAL(text)    new_node(CST_FLOAT, text, NULL, NULL)
#define ID(text)      new_node(VAR,       text, NULL, NULL)
#define BIN(symbol, left_child, right_child) \
        new_node(OP, symbol, left_child, right_child)

void print_expr(Node *node) {  /* printing with parentheses */
    if (node->kind != OP) { printf("%s", node->text); return; }
    printf("(");
    print_expr(node->left);
    printf(" %s ", node->text);
    print_expr(node->right);
    printf(")");
}
/* ---------- 4. The type checker ---------- */
int is_numeric(Type type) { return type == T_INT || type == T_FLOAT; }

void error(const char *message, Node *node) {
    printf("   error : %s in ", message); print_expr(node); printf("\n");
}

Type check(Node *node) {
    Type type;
    switch (node->kind) {
    case CST_INT:   return T_INT;
    case CST_FLOAT: return T_FLOAT;
    case CST_BOOL:  return T_BOOL;
    case VAR:
        if (lookup(node->text, &type)) return type;
        printf("   error : '%s' is not declared\n", node->text);
        return T_ERROR;
    case OP: break;
    }
    Type left_type  = check(node->left);
    Type right_type = check(node->right);
    /* no cascading errors */
    if (left_type == T_ERROR || right_type == T_ERROR) return T_ERROR;
    const char *operator = node->text;

    if (strcmp(operator, "+") == 0 || strcmp(operator, "-") == 0 ||
        strcmp(operator, "*") == 0 || strcmp(operator, "/") == 0) {
        if (!is_numeric(left_type) || !is_numeric(right_type)) {
            error("non-numeric operands", node); return T_ERROR;
        }
        if (left_type == T_INT && right_type == T_INT) return T_INT;
        if (left_type != right_type)
            printf("   note : conversion int -> float inserted\n");
        return T_FLOAT;
    }
    if (strcmp(operator, "%") == 0) {
        if (left_type == T_INT && right_type == T_INT) return T_INT;
        error("% requires two ints", node); return T_ERROR;
    }
    if (strcmp(operator, "<") == 0 || strcmp(operator, "==") == 0) {
        if (is_numeric(left_type) && is_numeric(right_type)) return T_BOOL;
        error("comparison of non-numbers", node); return T_ERROR;
    }
    if (strcmp(operator, "&&") == 0 || strcmp(operator, "||") == 0) {
        if (left_type == T_BOOL && right_type == T_BOOL) return T_BOOL;
        error("&& and || require bools", node); return T_ERROR;
    }
    error("unknown operator", node);
    return T_ERROR;
}
/* ---------- 5. Checking statements ---------- */
void assignment(const char *name, Node *expr) {
    Type variable_type, expression_type;
    printf("%s = ", name); print_expr(expr); printf("\n");
    if (!lookup(name, &variable_type)) {
        printf("   error : '%s' is not declared\n", name);
        return;
    }
    expression_type = check(expr);
    if (expression_type == T_ERROR) return;
    if (variable_type == expression_type) printf("   ok\n");
    else if (variable_type == T_FLOAT && expression_type == T_INT)
        printf("   ok (conversion int -> float)\n");
    else printf("   error : cannot store type %s in type %s\n",
                type_name[expression_type], type_name[variable_type]);
}

void if_statement(Node *condition) {
    printf("if "); print_expr(condition); printf("\n");
    Type type = check(condition);
    if (type == T_BOOL) printf("   ok\n");
    else if (type != T_ERROR)
        printf("   error : the condition is %s, bool expected\n", type_name[type]);
}

int main(void) {
    declare("i", T_INT); declare("x", T_FLOAT); declare("ok", T_BOOL);

    printf("--- expressions ---\n");
    Node *expressions[] = {
        BIN("+", ID("i"), BIN("*", INTEGER("2"), ID("i"))),
        BIN("+", ID("x"), ID("i")),
        BIN("&&", BIN("<", ID("i"), ID("x")), ID("ok")),
        BIN("+", ID("i"), ID("ok")),
        BIN("*", ID("y"), INTEGER("2")),
        BIN("%", ID("i"), REAL("2.5")),
    };
    for (int i = 0; i < 6; i++) {
        print_expr(expressions[i]); printf("\n");
        Type type = check(expressions[i]);
        printf("   => type %s\n", type_name[type]);
    }

    printf("--- statements ---\n");
    assignment("x", BIN("+", ID("i"), INTEGER("1")));
    assignment("i", BIN("*", ID("x"), INTEGER("2")));
    if_statement(ID("i"));
    if_statement(BIN("<", ID("i"), INTEGER("10")));
    return 0;
}
