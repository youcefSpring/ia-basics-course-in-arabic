#include <stdio.h>
#include <ctype.h>
#include <string.h>

/* Grammar:  D -> int L ;      L -> id | id , L
   Mini lexer: words made of letters, and the symbols , ; */
const char *cursor;
char lexeme[32];                       /* current lexeme */

void read_next(void) {                 /* reads the next lexeme into lexeme */
    while (*cursor == ' ') cursor++;
    int length = 0;
    if (isalpha(*cursor)) while (isalpha(*cursor)) lexeme[length++] = *cursor++;
    else if (*cursor != '\0') lexeme[length++] = *cursor++;
    lexeme[length] = '\0';             /* "" = end of the text */
}

int is_id(void) { return isalpha(lexeme[0]) && strcmp(lexeme, "int") != 0; }

int error(const char *expected) {
    printf("  error: %s expected, found '%s'\n", expected, lexeme);
    /* panic mode: skip up to ';' then start again */
    while (strcmp(lexeme, ";") != 0 && lexeme[0] != '\0') read_next();
    if (lexeme[0] != '\0') read_next();
    return 0;
}

int variable_list(void) {              /* L -> id | id , L */
    if (!is_id()) return error("identifier");
    printf("  variable %s\n", lexeme);
    read_next();
    if (strcmp(lexeme, ",") == 0) { read_next(); return variable_list(); }
    return 1;
}

void declaration(void) {               /* D -> int L ; */
    if (strcmp(lexeme, "int") != 0) { error("int"); return; }
    read_next();
    if (!variable_list()) return;
    if (strcmp(lexeme, ";") != 0) { error("';'"); return; }
    read_next();
    printf("  correct declaration\n");
}

int main(void) {
    cursor = "int age, mark; int , total; int price tax; int counter;";
    read_next();
    while (lexeme[0] != '\0') declaration();
    return 0;
}
