#include <stdio.h>
#include <stdlib.h>

/* ---------- L'arbre abstrait (AST) ---------- */
typedef enum { NUM, VAR, OP, AFF, SI, TANTQUE, SEQ } Genre;

typedef struct Noeud {
    Genre genre;
    int valeur;                   /* NUM                          */
    const char *nom;              /* VAR, AFF : nom de variable   */
    char operateur;               /* OP : '+', '-', '*', '<', '>' */
    struct Noeud *gauche, *droite;
    struct Noeud *sinon;          /* SI : branche sinon (ou NULL) */
} Noeud;

Noeud *nouveau(Genre genre) {
    Noeud *noeud = calloc(1, sizeof(Noeud));
    noeud->genre = genre;
    return noeud;
}
Noeud *num(int valeur) {
    Noeud *noeud = nouveau(NUM); noeud->valeur = valeur; return noeud;
}
Noeud *var(const char *nom) {
    Noeud *noeud = nouveau(VAR); noeud->nom = nom; return noeud;
}
Noeud *operation(char operateur, Noeud *gauche, Noeud *droite) {
    Noeud *noeud = nouveau(OP);
    noeud->operateur = operateur; noeud->gauche = gauche; noeud->droite = droite;
    return noeud;
}
Noeud *affectation(const char *nom, Noeud *expression) {
    Noeud *noeud = nouveau(AFF); noeud->nom = nom; noeud->droite = expression;
    return noeud;
}
Noeud *si(Noeud *condition, Noeud *alors, Noeud *sinon) {
    Noeud *noeud = nouveau(SI);
    noeud->gauche = condition; noeud->droite = alors; noeud->sinon = sinon;
    return noeud;
}
Noeud *tantque(Noeud *condition, Noeud *corps) {
    Noeud *noeud = nouveau(TANTQUE); noeud->gauche = condition; noeud->droite = corps;
    return noeud;
}
Noeud *sequence(Noeud *premiere, Noeud *seconde) {
    Noeud *noeud = nouveau(SEQ); noeud->gauche = premiere; noeud->droite = seconde;
    return noeud;
}

/* ---------- Generation du code a trois adresses ---------- */
int nb_temporaires = 0, nb_etiquettes = 0;

/* newtemp : fabrique un nouveau nom t1, t2, ... */
void newtemp(char *nom) { sprintf(nom, "t%d", ++nb_temporaires); }
/* newlabel : fabrique une nouvelle etiquette L1, L2, ... */
int newlabel(void) { return ++nb_etiquettes; }

/* gen_expr ecrit dans 'resultat' le nom qui contient la valeur de expr */
void gen_expr(Noeud *expr, char *resultat) {
    char nom_gauche[16], nom_droit[16];
    switch (expr->genre) {
    case NUM: sprintf(resultat, "%d", expr->valeur); break;
    case VAR: sprintf(resultat, "%s", expr->nom);    break;
    case OP:
        gen_expr(expr->gauche, nom_gauche);
        gen_expr(expr->droite, nom_droit);
        newtemp(resultat);
        printf("    %s = %s %c %s\n", resultat, nom_gauche, expr->operateur, nom_droit);
        break;
    default: break;
    }
}

void gen_instr(Noeud *instr) {
    char valeur[16];
    switch (instr->genre) {
    case AFF:
        gen_expr(instr->droite, valeur);
        printf("    %s = %s\n", instr->nom, valeur);
        break;
    case SEQ:
        gen_instr(instr->gauche);
        gen_instr(instr->droite);
        break;
    case SI: {
        int etiq_sinon = newlabel(), etiq_fin = newlabel();
        gen_expr(instr->gauche, valeur);
        printf("    ifFalse %s goto L%d\n", valeur, etiq_sinon);
        gen_instr(instr->droite);
        printf("    goto L%d\n", etiq_fin);
        printf("L%d:\n", etiq_sinon);
        if (instr->sinon) gen_instr(instr->sinon);
        printf("L%d:\n", etiq_fin);
        break;
    }
    case TANTQUE: {
        int etiq_debut = newlabel(), etiq_fin = newlabel();
        printf("L%d:\n", etiq_debut);
        gen_expr(instr->gauche, valeur);
        printf("    ifFalse %s goto L%d\n", valeur, etiq_fin);
        gen_instr(instr->droite);
        printf("    goto L%d\n", etiq_debut);
        printf("L%d:\n", etiq_fin);
        break;
    }
    default: break;
    }
}

int main(void) {
    /* x = a + b * c;
       if (x > 10) y = x - 1; else y = 0;
       while (i < n) { somme = somme + i; i = i + 1; }          */
    Noeud *programme =
      sequence(affectation("x", operation('+', var("a"),
                                 operation('*', var("b"), var("c")))),
      sequence(si(operation('>', var("x"), num(10)),
                  affectation("y", operation('-', var("x"), num(1))),
                  affectation("y", num(0))),
               tantque(operation('<', var("i"), var("n")),
                       sequence(affectation("somme", operation('+', var("somme"), var("i"))),
                                affectation("i", operation('+', var("i"), num(1)))))));
    gen_instr(programme);
    return 0;
}
