#include <stdio.h>
#include <string.h>

enum { ID, PLUS, TIMES, LPAREN, RPAREN, END };    /* terminals (ACTION)    */
enum { E, T, F };                                 /* non-terminals (GOTO)  */
const char *terminal_name[] = { "id", "+", "*", "(", ")", "$" };

/* Rules: left side, length of the right side, text */
int left_side[7] = { -1, E, E, T, T, F, F };
int length[7]    = {  0, 3, 1, 3, 1, 3, 1 };
const char *rule_text[7] = { "", "E -> E + T", "E -> T", "T -> T * F",
                             "T -> F", "F -> ( E )", "F -> id" };

/* ACTION coding: s(n) = shift to n, r(n) = reduce by rule n */
#define s(n) (n)
#define r(n) (-(n))
#define ACC 100
                    /*  id     +      *      (      )      $   */
int ACTION[12][6] = {
    /* 0  */ { s(5),  0,     0,     s(4),  0,     0    },
    /* 1  */ { 0,     s(6),  0,     0,     0,     ACC  },
    /* 2  */ { 0,     r(2),  s(7),  0,     r(2),  r(2) },
    /* 3  */ { 0,     r(4),  r(4),  0,     r(4),  r(4) },
    /* 4  */ { s(5),  0,     0,     s(4),  0,     0    },
    /* 5  */ { 0,     r(6),  r(6),  0,     r(6),  r(6) },
    /* 6  */ { s(5),  0,     0,     s(4),  0,     0    },
    /* 7  */ { s(5),  0,     0,     s(4),  0,     0    },
    /* 8  */ { 0,     s(6),  0,     0,     s(11), 0    },
    /* 9  */ { 0,     r(1),  s(7),  0,     r(1),  r(1) },
    /* 10 */ { 0,     r(3),  r(3),  0,     r(3),  r(3) },
    /* 11 */ { 0,     r(5),  r(5),  0,     r(5),  r(5) },
};
                    /*  E   T   F  */
int GOTO[12][3] = {
    /* 0 */ { 1, 2, 3 },   /* 1 */ { 0, 0, 0 },   /* 2 */ { 0, 0, 0 },
    /* 3 */ { 0, 0, 0 },   /* 4 */ { 8, 2, 3 },   /* 5 */ { 0, 0, 0 },
    /* 6 */ { 0, 9, 3 },   /* 7 */ { 0, 0, 10 },  /* 8 */ { 0, 0, 0 },
    /* 9 */ { 0, 0, 0 },   /* 10 */ { 0, 0, 0 },  /* 11 */ { 0, 0, 0 },
};

int stack[100], top = -1;        /* stack of STATES */

/* Print one trace line: stack | remaining input | action */
void show(int *input, int position, const char *label) {
    char line[64] = "";
    for (int rank = 0; rank <= top; rank++)
        sprintf(line + strlen(line), "%d ", stack[rank]);
    printf("%-14s|", line);
    line[0] = '\0';
    for (int rank = position; ; rank++) {
        strcat(line, " "); strcat(line, terminal_name[input[rank]]);
        if (input[rank] == END) break;
    }
    printf("%-16s| %s\n", line, label);
}

int main(void) {
    int input[] = { LPAREN, ID, RPAREN, TIMES, ID, END };  /* ( id ) * id $ */
    int position = 0;                                 /* symbol read    */
    char label[40];
    stack[++top] = 0;                                 /* initial state  */
    printf("%-14s|%-16s| %s\n", "Stack", " Input", "Action");
    while (1) {
        int state = stack[top];
        int read_symbol = input[position];
        int action_code = ACTION[state][read_symbol];
        if (action_code == ACC) { show(input, position, "ACCEPT"); return 0; }
        if (action_code == 0)   { show(input, position, "ERROR");  return 1; }
        if (action_code > 0) {                        /* shift */
            sprintf(label, "shift %d", action_code);
            show(input, position, label);
            stack[++top] = action_code;
            position++;
        } else {                                      /* reduce */
            int rule_number = -action_code;
            sprintf(label, "reduce %s", rule_text[rule_number]);
            show(input, position, label);
            top -= length[rule_number];               /* pop |rhs| states */
            int uncovered_state = stack[top];
            int A = left_side[rule_number];
            stack[++top] = GOTO[uncovered_state][A];  /* push GOTO(state, A) */
        }
    }
}
