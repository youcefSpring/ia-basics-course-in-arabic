#include <stdio.h>
#include <string.h>

/* resultat = operande1 operateur operande2  (code a trois adresses) */
typedef struct {
    char resultat[4], operande1[4];
    char operateur;
    char operande2[4];
} Quadruplet;

const char *mnemonique(char operateur) {
    return operateur == '+' ? "ADD" : operateur == '-' ? "SUB" : "MUL";
}

/* ---- Version 1 : naive, tout passe par la memoire ---- */
void generer_naif(Quadruplet *code, int nb_quads) {
    for (int k = 0; k < nb_quads; k++) {
        printf("    LD  R1, %s\n", code[k].operande1);
        printf("    LD  R2, %s\n", code[k].operande2);
        printf("    %s R1, R1, R2\n", mnemonique(code[k].operateur));
        printf("    ST  %s, R1\n", code[k].resultat);
    }
}

/* ---- Version 2 : descripteur de registres ---- */
#define NB_REGISTRES 8
char contenu_registre[NB_REGISTRES + 1][4];   /* nom de la valeur dans Rr */
int  registre_libre = 1;            /* prochain registre libre (pas de vidage ici) */

int registre_contenant(const char *nom) {     /* Rr contient-il deja nom ? */
    for (int r = 1; r < registre_libre; r++)
        if (strcmp(contenu_registre[r], nom) == 0) return r;
    return 0;
}

int registre_pour(const char *nom) {          /* trouve ou charge nom */
    int reg = registre_contenant(nom);
    if (reg == 0) {
        reg = registre_libre++;
        printf("    LD  R%d, %s\n", reg, nom);
        strcpy(contenu_registre[reg], nom);
    }
    return reg;
}

void generer_avec_descripteur(Quadruplet *code, int nb_quads) {
    for (int k = 0; k < nb_quads; k++) {
        int reg_op1 = registre_pour(code[k].operande1);
        int reg_op2 = registre_pour(code[k].operande2);
        int reg_res = registre_libre++;
        printf("    %s R%d, R%d, R%d\n", mnemonique(code[k].operateur),
               reg_res, reg_op1, reg_op2);
        strcpy(contenu_registre[reg_res], code[k].resultat);
        if (code[k].resultat[0] != 't')   /* une vraie variable : on la range */
            printf("    ST  %s, R%d\n", code[k].resultat, reg_res);
    }
}

int main(void) {
    /* d = (a - b) + (a - c) + (a - c) */
    Quadruplet code[] = {
        {"t1", "a",  '-', "b"},
        {"t2", "a",  '-', "c"},
        {"t3", "t1", '+', "t2"},
        {"d",  "t3", '+', "t2"},
    };
    printf("naif :\n");             generer_naif(code, 4);
    printf("avec descripteur :\n"); generer_avec_descripteur(code, 4);
    return 0;
}
