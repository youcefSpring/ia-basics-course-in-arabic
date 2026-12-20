#include <stdio.h>

/* C11 : _Generic choisit une expression selon le TYPE de valeur */
#define nom_type(valeur) _Generic((valeur), \
    int: "int", double: "double", char *: "char*", default: "autre")

int main(void) {
    printf("%s\n", nom_type(42));
    printf("%s\n", nom_type(4.2));
    printf("%s\n", nom_type("42"));
    printf("%s\n", nom_type('4'));
    return 0;
}
