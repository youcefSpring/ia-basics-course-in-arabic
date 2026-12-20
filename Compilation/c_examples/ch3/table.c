#include <stdio.h>

/* AFD de (a|b)*abb donne par sa table de transitions.
   Lignes = etats A,B,C,D ; colonnes = 'a', 'b'. */
int TRANSITIONS[4][2] = {
    /*        a  b  */
    /* A */ { 1, 0 },
    /* B */ { 1, 2 },
    /* C */ { 1, 3 },
    /* D */ { 1, 0 },
};

int accepte(const char *mot) {
    int etat = 0;                             /* on part de A */
    for (int position = 0; mot[position] != '\0'; position++) {
        if (mot[position] != 'a' && mot[position] != 'b') return 0;
        etat = TRANSITIONS[etat][mot[position] - 'a'];  /* 'a'->0, 'b'->1 */
    }
    return etat == 3;                         /* D est final */
}

int main(void) {
    const char *essais[] = { "abb", "aabb", "babb", "ab", "abba", "bbabb" };
    for (int num_essai = 0; num_essai < 6; num_essai++)
        printf("%-6s -> %s\n", essais[num_essai],
               accepte(essais[num_essai]) ? "oui" : "non");
    return 0;
}
