typedef enum { INT, FLOAT, CHAR, POINTER, ARRAY, FUNCTION } Constructor;

typedef struct TypeExpr {
    Constructor constructor;         /* base type or constructor     */
    int size;                        /* number of cells if ARRAY     */
    struct TypeExpr *sub_type;       /* element, target or parameter */
    struct TypeExpr *result_type;    /* result of a FUNCTION         */
} TypeExpr;
