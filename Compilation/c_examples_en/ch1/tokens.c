#include <stdio.h>

typedef enum { NUMBER, PLUS, TIMES } TokenType;

typedef struct {
    TokenType type;
    int       value;   /* only used when type == NUMBER */
} Token;

const char *type_name(TokenType type) {
    switch (type) {
        case NUMBER: return "NUMBER";
        case PLUS:   return "PLUS";
        case TIMES:  return "TIMES";
    }
    return "?";
}

int main(void) {
    Token tokens[3] = { {NUMBER, 7}, {PLUS, 0}, {NUMBER, 3} };
    for (int index = 0; index < 3; index++)
        printf("%s ", type_name(tokens[index].type));
    printf("\n");
    return 0;
}
