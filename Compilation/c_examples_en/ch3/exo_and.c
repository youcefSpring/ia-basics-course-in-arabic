#include <stdio.h>
#include <ctype.h>
#include <string.h>

/* ---------- 1. The token types ---------- */
typedef enum {
    KW_INT, KW_IF, KW_ELSE, KW_WHILE, KW_RETURN,   /* keywords      */
    ID, NUM,                                       /* ids, numbers  */
    ASSIGN, EQ, NEQ, LT, LE, GT, GE,               /* = == != < <= > >= */
    PLUS, MINUS, TIMES, DIV, MOD, AND, OR,
    LPAREN, RPAREN, LBRACE, RBRACE, SEMI,          /* ( ) { } ;     */
    END, ERROR
} TokenType;

const char *NAMES[] = {
    "KW_INT", "KW_IF", "KW_ELSE", "KW_WHILE", "KW_RETURN",
    "ID", "NUM",
    "ASSIGN", "EQ", "NEQ", "LT", "LE", "GT", "GE",
    "PLUS", "MINUS", "TIMES", "DIV", "MOD", "AND", "OR",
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
        case '%': token.type = MOD; break;
        case '&': if (*cursor == '&') {
                      cursor++; strcpy(token.lexeme, "&&"); token.type = AND;
                  }
                  else token.type = ERROR;
                  break;
        case '|': if (*cursor == '|') {
                      cursor++; strcpy(token.lexeme, "||"); token.type = OR;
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

/* ---------- 4. Test program ---------- */
int main(void) {
    cursor = "if (age % 2 == 0 && adult || enrolled & active)";
    Token token;
    do {
        token = next_token();
        if (token.type == ERROR)
            printf("line %d : ERROR     unknown %s\n",
                   token.line, token.lexeme);
        else
            printf("line %d : %-9s %s\n",
                   token.line, NAMES[token.type], token.lexeme);
    } while (token.type != END);
    return 0;
}
