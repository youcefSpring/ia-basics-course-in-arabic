#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>

const char *cursor;      /* reading position in the text       */
char current_token;      /* current character (the token)      */
int depth = 0;           /* depth, used to indent the trace    */

void advance(void) {                 /* move to the next token */
    do { current_token = *cursor++; } while (current_token == ' ');
}
void error(const char *message) {
    printf("Error: %s (read '%c')\n", message,
           current_token ? current_token : '$');
    exit(1);
}
void expect(char expected) {         /* check and consume a terminal */
    if (current_token == expected) advance();
    else error("unexpected terminal");
}
void trace(const char *name) {
    printf("%*s%s\n", 2 * depth, "", name);
}

void E(void); void E_prime(void); void T(void); void T_prime(void); void F(void);

void E(void) {                       /* E  -> T E'           */
    trace("E"); depth++;
    T(); E_prime();
    depth--;
}
void E_prime(void) {                 /* E' -> + T E' | eps   */
    trace("E'"); depth++;
    if (current_token == '+') { expect('+'); T(); E_prime(); }
    depth--;
}
void T(void) {                       /* T  -> F T'           */
    trace("T"); depth++;
    F(); T_prime();
    depth--;
}
void T_prime(void) {                 /* T' -> * F T' | eps   */
    trace("T'"); depth++;
    if (current_token == '*') { expect('*'); F(); T_prime(); }
    depth--;
}
void F(void) {                       /* F  -> ( E ) | id     */
    trace("F"); depth++;
    if (current_token == '(') { expect('('); E(); expect(')'); }
    else if (isalpha(current_token)) { trace("id"); advance(); }
    else error("expected an id or '('");
    depth--;
}

int main(void) {
    cursor = "a + b * c";
    advance();
    E();
    if (current_token == '\0') printf("Word accepted.\n");
    else error("extra characters");
    return 0;
}
