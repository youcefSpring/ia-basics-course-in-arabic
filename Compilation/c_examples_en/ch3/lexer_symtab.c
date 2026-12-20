#include <stdio.h>
#include <ctype.h>
#include <string.h>

/* ---------- 1. The token types ---------- */
typedef enum {
    KW_INT, KW_IF, KW_ELSE, KW_WHILE, KW_RETURN,   /* keywords      */
    ID, NUM,                                       /* ids, numbers  */
    ASSIGN, EQ, NEQ, LT, LE, GT, GE,               /* = == != < <= > >= */
    PLUS, MINUS, TIMES, DIV,
    LPAREN, RPAREN, LBRACE, RBRACE, SEMI,          /* ( ) { } ;     */
    END, ERROR
} TokenType;

const char *NAMES[] = {
    "KW_INT", "KW_IF", "KW_ELSE", "KW_WHILE", "KW_RETURN",
    "ID", "NUM",
    "ASSIGN", "EQ", "NEQ", "LT", "LE", "GT", "GE",
    "PLUS", "MINUS", "TIMES", "DIV",
    "LPAREN", "RPAREN", "LBRACE", "RBRACE", "SEMI",
    "END", "ERROR"
};

typedef struct {
    TokenType type;
    char      lexeme[64];
    int       line;
} Token;

/* ---------- 2. Keyword table ---------- */
struct { const char *word; TokenType type; } KEYWORDS[] = {
    {"int", KW_INT}, {"if", KW_IF}, {"else", KW_ELSE},
    {"while", KW_WHILE}, {"return", KW_RETURN}
};

TokenType keyword_or_id(const char *lexeme) {
    for (int i = 0; i < 5; i++)
        if (strcmp(KEYWORDS[i].word, lexeme) == 0) return KEYWORDS[i].type;
    return ID;
}

/* ---------- 3. The scanner ---------- */
const char *cursor;      /* cursor in the source text */
int line = 1;

Token next_token(void) {
    Token token;
    /* a) skip white space and comments */
    for (;;) {
        if (*cursor == '\n') { line++; cursor++; }
        else if (isspace(*cursor)) cursor++;
        else if (cursor[0] == '/' && cursor[1] == '/') {            /* // ...   */
            while (*cursor != '\n' && *cursor != '\0') cursor++;
        }
        else if (cursor[0] == '/' && cursor[1] == '*') {            /* ... */
            cursor += 2;
            while (*cursor != '\0' && !(cursor[0] == '*' && cursor[1] == '/')) {
                if (*cursor == '\n') line++;
                cursor++;
            }
            if (*cursor != '\0') cursor += 2;
        }
        else break;
    }
    token.line = line;
    const char *start = cursor;

    /* b) end of the text */
    if (*cursor == '\0') {
        token.type = END; strcpy(token.lexeme, "EOF");
        return token;
    }

    /* c) identifier or keyword: letter (letter|digit|_)* */
    if (isalpha(*cursor) || *cursor == '_') {
        while (isalnum(*cursor) || *cursor == '_') cursor++;
        int length = cursor - start;
        strncpy(token.lexeme, start, length); token.lexeme[length] = '\0';
        token.type = keyword_or_id(token.lexeme);
        return token;
    }

    /* d) integer number: digit+ */
    if (isdigit(*cursor)) {
        while (isdigit(*cursor)) cursor++;
        int length = cursor - start;
        strncpy(token.lexeme, start, length); token.lexeme[length] = '\0';
        token.type = NUM;
        return token;
    }

    /* e) operators: sometimes we look at the next character */
    char character = *cursor++;
    token.lexeme[0] = character; token.lexeme[1] = '\0';
    switch (character) {
        case '=': if (*cursor == '=') {
                      cursor++; strcpy(token.lexeme, "=="); token.type = EQ;
                  }
                  else token.type = ASSIGN;
                  break;
        case '<': if (*cursor == '=') {
                      cursor++; strcpy(token.lexeme, "<="); token.type = LE;
                  }
                  else token.type = LT;
                  break;
        case '>': if (*cursor == '=') {
                      cursor++; strcpy(token.lexeme, ">="); token.type = GE;
                  }
                  else token.type = GT;
                  break;
        case '!': if (*cursor == '=') {
                      cursor++; strcpy(token.lexeme, "!="); token.type = NEQ;
                  }
                  else token.type = ERROR;
                  break;
        case '+': token.type = PLUS;   break;
        case '-': token.type = MINUS;  break;
        case '*': token.type = TIMES;  break;
        case '/': token.type = DIV;    break;
        case '(': token.type = LPAREN; break;
        case ')': token.type = RPAREN; break;
        case '{': token.type = LBRACE; break;
        case '}': token.type = RBRACE; break;
        case ';': token.type = SEMI;   break;
        default:  token.type = ERROR;
    }
    return token;
}

/* ---------- 4. Symbol table ---------- */
char SYMBOLS[100][64];
int symbol_count = 0;

int insert(const char *name) {           /* returns the number (1, 2, ...) */
    for (int i = 0; i < symbol_count; i++)
        if (strcmp(SYMBOLS[i], name) == 0) return i + 1;
    strcpy(SYMBOLS[symbol_count], name);
    return ++symbol_count;
}

int main(void) {
    cursor = "sum = 0; index = 1;\n"
             "while (index <= limit) {\n"
             "    sum = sum + index; index = index + 1; }\n";
    Token token;
    for (token = next_token(); token.type != END; token = next_token()) {
        if (token.type == ID)       printf("<ID,%d> ", insert(token.lexeme));
        else if (token.type == NUM) printf("<NUM,%s> ", token.lexeme);
        else                        printf("<%s> ", token.lexeme);
        if (token.type == SEMI || token.type == LBRACE) printf("\n");
    }
    printf("\nSymbol table:\n");
    for (int i = 0; i < symbol_count; i++)
        printf("  %d : %s\n", i + 1, SYMBOLS[i]);
    return 0;
}
