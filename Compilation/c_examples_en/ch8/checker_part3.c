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
