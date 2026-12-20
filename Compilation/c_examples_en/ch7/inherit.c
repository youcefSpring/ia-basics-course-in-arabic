#include <stdio.h>
#include <ctype.h>

const char *cursor;

/* T -> nb            T.val = nb.value                          */
int term(void) {
    int number = 0;
    while (isdigit(*cursor)) {
        number = number * 10 + (*cursor - '0');
        cursor++;
    }
    return number;
}

/* R -> - T R1        R1.inh = R.inh - T.val ;  R.syn = R1.syn
   R -> epsilon       R.syn  = R.inh                            */
int rest(int inherited_value) {  /* inh : inherited attribute */
    if (*cursor == '-') {
        cursor++;
        int term_value = term();
        printf("   R.inh = %d, T.val = %d\n", inherited_value, term_value);
        return rest(inherited_value - term_value);  /* R1.inh = R.inh - T.val */
    }
    return inherited_value;  /* epsilon : syn = inh */
}

/* E -> T R           R.inh = T.val ;  E.val = R.syn            */
int expression(void) {
    int term_value = term();
    return rest(term_value);
}

int main(void) {
    cursor = "20-5-3";
    printf("20-5-3 :\n");
    int result = expression();
    printf("value = %d\n", result);
    return 0;
}
