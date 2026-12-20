#include <stdio.h>
#include <string.h>

typedef struct {
    char name[32];
    char type[16];
} Symbol;

Symbol table[100];
int symbol_count = 0;

/* returns the index of the symbol, or -1 if it is missing */
int lookup(const char *name) {
    for (int i = 0; i < symbol_count; i++)
        if (strcmp(table[i].name, name) == 0) return i;
    return -1;
}

/* adds the symbol if it does not exist yet */
int insert(const char *name, const char *type) {
    int index = lookup(name);
    if (index >= 0) return index;
    strcpy(table[symbol_count].name, name);
    strcpy(table[symbol_count].type, type);
    return symbol_count++;
}

int main(void) {
    insert("position", "float");
    insert("initial",  "float");
    insert("rate",     "float");
    insert("rate",     "float");   /* already there: no duplicate */
    for (int i = 0; i < symbol_count; i++)
        printf("%d | %-8s | %s\n", i + 1, table[i].name, table[i].type);
    printf("lookup(\"rate\") -> %d\n", lookup("rate") + 1);
    printf("lookup(\"time\") -> %d\n", lookup("time") + 1);
    return 0;
}
