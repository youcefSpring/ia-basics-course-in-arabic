#include <stdio.h>
#include <stdlib.h>
const char *cursor; char current_token;
void advance(void) { do { current_token = *cursor++; } while (current_token == ' '); }
void error(const char *message) { printf("Error: %s (read '%c')\n", message, current_token ? current_token : '$'); exit(1); }
void expect(char expected) { if (current_token == expected) advance(); else error("unexpected terminal"); }
void S(void);
void L_prime(void) {                 /* L' -> , S L' | eps  */
    if (current_token == ',') { expect(','); S(); L_prime(); }
}
void L(void) {                       /* L  -> S L'          */
    S(); L_prime();
}
void S(void) {                       /* S  -> ( L ) | a     */
    if (current_token == '(')      { expect('('); L(); expect(')'); }
    else if (current_token == 'a') { expect('a'); }
    else error("expected '(' or 'a'");
}
int main(void) { cursor = "(a,(a,a))"; advance(); S(); printf(current_token=='\0'?"accepted\n":"rejected\n"); return 0; }
