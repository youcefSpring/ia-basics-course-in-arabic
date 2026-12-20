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
