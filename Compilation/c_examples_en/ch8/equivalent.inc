/* returns 1 if type1 and type2 have the same structure */
int equivalent(TypeExpr *type1, TypeExpr *type2) {
    /* different constructors */
    if (type1->constructor != type2->constructor) return 0;
    switch (type1->constructor) {
    case INT: case FLOAT: case CHAR:
        return 1;  /* same base type */
    case POINTER:
        return equivalent(type1->sub_type, type2->sub_type);
    case ARRAY:
        return type1->size == type2->size
            && equivalent(type1->sub_type, type2->sub_type);
    case FUNCTION:
        return equivalent(type1->sub_type, type2->sub_type)
            && equivalent(type1->result_type, type2->result_type);
    }
    return 0;
}
