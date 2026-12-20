#include <stdio.h>
#include <string.h>
#include <ctype.h>

/* Expression grammar (i = identifier):
     rule 1 : E -> E+T     rule 2 : E -> T
     rule 3 : T -> T*F     rule 4 : T -> F
     rule 5 : F -> (E)     rule 6 : F -> i
   Non-terminals are the capital letters. */
const char  LEFT[]  = { 0, 'E', 'E', 'T', 'T', 'F', 'F' };
const char *RIGHT[] = { "", "E+T", "T", "T*F", "F", "(E)", "i" };

/* Replaces the leftmost (or rightmost) non-terminal
   with the right-hand side of rule rule_number. */
void apply(char *form, int rule_number, int leftmost) {
    int length = strlen(form), nt_position = -1;
    for (int k = 0; k < length; k++)
        if (isupper(form[k])) { nt_position = k; if (leftmost) break; }
    if (nt_position < 0 || form[nt_position] != LEFT[rule_number]) {
        printf("  rule %d impossible here!\n", rule_number);
        return;
    }
    char rest[100];
    strcpy(rest, form + nt_position + 1);      /* what follows the non-terminal */
    strcpy(form + nt_position, RIGHT[rule_number]);  /* write the right-hand side */
    strcat(form, rest);                        /* then glue the rest back */
}

void derive(const int *rule_list, int step_count, int leftmost) {
    char form[100] = "E";
    printf("   %s\n", form);
    for (int k = 0; k < step_count; k++) {
        apply(form, rule_list[k], leftmost);
        printf("=> %-8s (rule %d)\n", form, rule_list[k]);
    }
}

int main(void) {
    int leftmost_rules[]  = { 1, 2, 4, 6, 3, 4, 6, 6 };   /* for i+i*i */
    int rightmost_rules[] = { 1, 3, 6, 4, 6, 2, 4, 6 };
    printf("Leftmost:\n");
    derive(leftmost_rules, 8, 1);
    printf("Rightmost:\n");
    derive(rightmost_rules, 8, 0);
    return 0;
}
