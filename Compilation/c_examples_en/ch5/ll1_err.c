#include <stdio.h>
#include <string.h>

/* Terminals 0..5, non-terminals 6..10 */
enum { ID, PLUS, TIMES, LPAREN, RPAREN, END,
       E, E_PRIME, T, T_PRIME, F };
const char *symbol_name[] = { "id", "+", "*", "(", ")", "$",
                              "E", "E'", "T", "T'", "F" };

/* Right-hand sides of the 8 rules (-1 marks the end) */
int right_side[9][4] = {
    { -1 },                          /* 0 : empty cell = error */
    { T, E_PRIME, -1 },              /* 1 : E  -> T E'         */
    { PLUS, T, E_PRIME, -1 },        /* 2 : E' -> + T E'       */
    { -1 },                          /* 3 : E' -> epsilon      */
    { F, T_PRIME, -1 },              /* 4 : T  -> F T'         */
    { TIMES, F, T_PRIME, -1 },       /* 5 : T' -> * F T'       */
    { -1 },                          /* 6 : T' -> epsilon      */
    { LPAREN, E, RPAREN, -1 },       /* 7 : F  -> ( E )        */
    { ID, -1 },                      /* 8 : F  -> id           */
};

/* Table M[non-terminal][terminal] : rule number, 0 = error */
int ll1_table[5][6] = {
/*            id  +  *  (  )  $  */
/* E  */    {  1, 0, 0, 1, 0, 0 },
/* E' */    {  0, 2, 0, 0, 3, 3 },
/* T  */    {  4, 0, 0, 4, 0, 0 },
/* T' */    {  0, 6, 5, 0, 6, 6 },
/* F  */    {  8, 0, 0, 7, 0, 0 },
};

int stack[100], top = -1;
void push(int symbol) { stack[++top] = symbol; }

/* Print one trace line: stack | remaining input | action */
void show(int *input, int position, const char *label) {
    char line[64] = "";
    for (int rank = 0; rank <= top; rank++) {
        strcat(line, symbol_name[stack[rank]]); strcat(line, " ");
    }
    printf("%-16s|", line);
    line[0] = '\0';
    for (int rank = position; ; rank++) {
        strcat(line, " "); strcat(line, symbol_name[input[rank]]);
        if (input[rank] == END) break;
    }
    printf("%-16s| %s\n", line, label);
}

int main(void) {
    int input[] = { ID, PLUS, TIMES, ID, END };       /* id + * id $    */
    int position = 0;                                 /* symbol read    */
    char label[40];
    push(END); push(E);
    printf("%-16s|%-16s| %s\n", "Stack", " Input", "Action");
    while (1) {
        int top_symbol = stack[top];
        int read_symbol = input[position];
        if (top_symbol == END && read_symbol == END) {
            show(input, position, "ACCEPT"); return 0;
        }
        if (top_symbol < E) {                 /* top = terminal */
            if (top_symbol != read_symbol) {
                show(input, position, "ERROR"); return 1;
            }
            sprintf(label, "read %s", symbol_name[read_symbol]);
            show(input, position, label);
            top--; position++;
        } else {                              /* top = non-terminal */
            int rule_number = ll1_table[top_symbol - E][read_symbol];
            if (rule_number == 0) {
                show(input, position, "ERROR"); return 1;
            }
            int *rhs = right_side[rule_number];
            int length = 0;
            strcpy(label, symbol_name[top_symbol]);
            strcat(label, " ->");
            while (rhs[length] != -1) {
                strcat(label, " ");
                strcat(label, symbol_name[rhs[length]]);
                length++;
            }
            if (length == 0) strcat(label, " eps");
            show(input, position, label);
            top--;
            for (int rank = length - 1; rank >= 0; rank--)
                push(rhs[rank]);              /* in reverse order! */
        }
    }
}
