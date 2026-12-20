    /* in check, right after the switch: */
    if (strcmp(node->text, "!") == 0) {  /* unary: a single child */
        Type left_type = check(node->left);
        if (left_type == T_ERROR) return T_ERROR;
        if (left_type == T_BOOL) return T_BOOL;
        error("! requires a bool", node); return T_ERROR;
    }

    /* in print_expr, after the first if: */
    if (node->right == NULL) {            /* unary operator */
        printf("%s", node->text);
        print_expr(node->left);
        return;
    }
