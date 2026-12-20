#include <stdio.h>
#include <string.h>

/* D -> T L      L.type = T.type      (inherited attribute)
   L -> L , id   add(id, L.type)
   L -> id       add(id, L.type)                         */

void add(const char *name, const char *type) {
    printf("table : %-3s of type %s\n", name, type);
}

/* L receives its type as a PARAMETER: the inherited attribute */
void identifier_list(char names[][8], int name_count, const char *inherited_type) {
    for (int i = 0; i < name_count; i++)
        add(names[i], inherited_type);
}

int main(void) {
    /* parsed declaration:  float a, b, c ; */
    const char *type_of_T = "float";  /* T.type (synthesized) */
    char names[3][8] = { "a", "b", "c" };
    identifier_list(names, 3, type_of_T);  /* L.type = T.type */
    return 0;
}
