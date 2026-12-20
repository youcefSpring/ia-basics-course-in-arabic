#include <stdio.h>

/* DFA of (a|b)*abb given by its transition table.
   Rows = states A,B,C,D ; columns = 'a', 'b'. */
int TRANSITIONS[4][2] = {
    /*        a  b  */
    /* A */ { 1, 0 },
    /* B */ { 1, 2 },
    /* C */ { 1, 3 },
    /* D */ { 1, 0 },
};

int accepts(const char *word) {
    int state = 0;                            /* start in A */
    for (int position = 0; word[position] != '\0'; position++) {
        if (word[position] != 'a' && word[position] != 'b') return 0;
        state = TRANSITIONS[state][word[position] - 'a'];  /* 'a'->0, 'b'->1 */
    }
    return state == 3;                        /* D is accepting */
}

int main(void) {
    const char *tests[] = { "abb", "aabb", "babb", "ab", "abba", "bbabb" };
    for (int test_number = 0; test_number < 6; test_number++)
        printf("%-6s -> %s\n", tests[test_number],
               accepts(tests[test_number]) ? "yes" : "no");
    return 0;
}
