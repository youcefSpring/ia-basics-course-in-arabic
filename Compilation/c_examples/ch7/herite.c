#include <stdio.h>
#include <ctype.h>

const char *curseur;

/* T -> nb            T.val = nb.valeur                         */
int terme(void) {
    int nombre = 0;
    while (isdigit(*curseur)) {
        nombre = nombre * 10 + (*curseur - '0');
        curseur++;
    }
    return nombre;
}

/* R -> - T R1        R1.her = R.her - T.val ;  R.syn = R1.syn
   R -> epsilon       R.syn  = R.her                            */
int reste(int valeur_heritee) {  /* her : attribut herite */
    if (*curseur == '-') {
        curseur++;
        int valeur_terme = terme();
        printf("   R.her = %d, T.val = %d\n", valeur_heritee, valeur_terme);
        return reste(valeur_heritee - valeur_terme);  /* R1.her = R.her - T.val */
    }
    return valeur_heritee;  /* epsilon : syn = her */
}

/* E -> T R           R.her = T.val ;  E.val = R.syn            */
int expression(void) {
    int valeur_terme = terme();
    return reste(valeur_terme);
}

int main(void) {
    curseur = "20-5-3";
    printf("20-5-3 :\n");
    int resultat = expression();
    printf("valeur = %d\n", resultat);
    return 0;
}
