#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ---------- 1. Les types du mini-langage ---------- */
typedef enum { T_INT, T_FLOAT, T_BOOL, T_ERREUR } Type;
const char *nomType[] = { "int", "float", "bool", "ERREUR" };

/* ---------- 2. La table des symboles ---------- */
typedef struct { char nom[16]; Type type; } Symbole;
Symbole table[50];
int nbSymboles = 0;

void declarer(const char *nom, Type type) {
    strcpy(table[nbSymboles].nom, nom);
    table[nbSymboles].type = type;
    nbSymboles++;
}

/* rend 1 et range le type dans *type si le nom est declare, 0 sinon */
int chercher(const char *nom, Type *type) {
    for (int i = 0; i < nbSymboles; i++)
        if (strcmp(table[i].nom, nom) == 0) { *type = table[i].type; return 1; }
    return 0;
}

/* ---------- 3. L'arbre abstrait des expressions ---------- */
typedef enum { CST_INT, CST_FLOAT, CST_BOOL, VAR, OP } Sorte;
typedef struct Noeud {
    Sorte sorte;
    char  texte[16];  /* nombre, nom de variable ou operateur */
    struct Noeud *gauche, *droit;
} Noeud;

Noeud *creer_noeud(Sorte sorte, const char *texte, Noeud *gauche, Noeud *droit) {
    Noeud *noeud = malloc(sizeof(Noeud));
    noeud->sorte = sorte;
    strcpy(noeud->texte, texte);
    noeud->gauche = gauche;
    noeud->droit = droit;
    return noeud;
}
#define ENT(texte)  creer_noeud(CST_INT,   texte, NULL, NULL)
#define REEL(texte) creer_noeud(CST_FLOAT, texte, NULL, NULL)
#define ID(texte)   creer_noeud(VAR,       texte, NULL, NULL)
#define BIN(symbole, fils_gauche, fils_droit) \
        creer_noeud(OP, symbole, fils_gauche, fils_droit)

void ecrire(Noeud *noeud) {  /* affichage avec parentheses */
    if (noeud->sorte != OP) { printf("%s", noeud->texte); return; }
    printf("(");
    ecrire(noeud->gauche);
    printf(" %s ", noeud->texte);
    ecrire(noeud->droit);
    printf(")");
}

/* ---------- 4. Le controleur de type ---------- */
int estNumerique(Type type) { return type == T_INT || type == T_FLOAT; }

void erreur(const char *message, Noeud *noeud) {
    printf("   erreur : %s dans ", message); ecrire(noeud); printf("\n");
}

Type verifier(Noeud *noeud) {
    Type type;
    switch (noeud->sorte) {
    case CST_INT:   return T_INT;
    case CST_FLOAT: return T_FLOAT;
    case CST_BOOL:  return T_BOOL;
    case VAR:
        if (chercher(noeud->texte, &type)) return type;
        printf("   erreur : '%s' n'est pas declaree\n", noeud->texte);
        return T_ERREUR;
    case OP: break;
    }
    Type type_gauche = verifier(noeud->gauche);
    Type type_droit  = verifier(noeud->droit);
    /* pas d'erreur en cascade */
    if (type_gauche == T_ERREUR || type_droit == T_ERREUR) return T_ERREUR;
    const char *operateur = noeud->texte;

    if (strcmp(operateur, "+") == 0 || strcmp(operateur, "-") == 0 ||
        strcmp(operateur, "*") == 0 || strcmp(operateur, "/") == 0) {
        if (!estNumerique(type_gauche) || !estNumerique(type_droit)) {
            erreur("operandes non numeriques", noeud); return T_ERREUR;
        }
        if (type_gauche == T_INT && type_droit == T_INT) return T_INT;
        if (type_gauche != type_droit)
            printf("   note : conversion int -> float inseree\n");
        return T_FLOAT;
    }
    if (strcmp(operateur, "%") == 0) {
        if (type_gauche == T_INT && type_droit == T_INT) return T_INT;
        erreur("% exige deux int", noeud); return T_ERREUR;
    }
    if (strcmp(operateur, "<") == 0 || strcmp(operateur, "==") == 0) {
        if (estNumerique(type_gauche) && estNumerique(type_droit)) return T_BOOL;
        erreur("comparaison de non-nombres", noeud); return T_ERREUR;
    }
    if (strcmp(operateur, "&&") == 0 || strcmp(operateur, "||") == 0) {
        if (type_gauche == T_BOOL && type_droit == T_BOOL) return T_BOOL;
        erreur("&& et || exigent des bool", noeud); return T_ERREUR;
    }
    erreur("operateur inconnu", noeud);
    return T_ERREUR;
}

/* ---------- 5. Controle des instructions ---------- */
void affectation(const char *nom, Noeud *expr) {
    Type type_variable, type_expression;
    printf("%s = ", nom); ecrire(expr); printf("\n");
    if (!chercher(nom, &type_variable)) {
        printf("   erreur : '%s' n'est pas declaree\n", nom);
        return;
    }
    type_expression = verifier(expr);
    if (type_expression == T_ERREUR) return;
    if (type_variable == type_expression) printf("   ok\n");
    else if (type_variable == T_FLOAT && type_expression == T_INT)
        printf("   ok (conversion int -> float)\n");
    else printf("   erreur : on ne peut pas ranger un %s dans un %s\n",
                nomType[type_expression], nomType[type_variable]);
}

void si(Noeud *condition) {
    printf("si "); ecrire(condition); printf("\n");
    Type type = verifier(condition);
    if (type == T_BOOL) printf("   ok\n");
    else if (type != T_ERREUR)
        printf("   erreur : la condition est %s, bool attendu\n", nomType[type]);
}

int main(void) {
    declarer("i", T_INT); declarer("x", T_FLOAT); declarer("ok", T_BOOL);

    printf("--- expressions ---\n");
    Noeud *expressions[] = {
        BIN("+", ID("i"), BIN("*", ENT("2"), ID("i"))),
        BIN("+", ID("x"), ID("i")),
        BIN("&&", BIN("<", ID("i"), ID("x")), ID("ok")),
        BIN("+", ID("i"), ID("ok")),
        BIN("*", ID("y"), ENT("2")),
        BIN("%", ID("i"), REEL("2.5")),
    };
    for (int i = 0; i < 6; i++) {
        ecrire(expressions[i]); printf("\n");
        Type type = verifier(expressions[i]);
        printf("   => type %s\n", nomType[type]);
    }

    printf("--- instructions ---\n");
    affectation("x", BIN("+", ID("i"), ENT("1")));
    affectation("i", BIN("*", ID("x"), ENT("2")));
    si(ID("i"));
    si(BIN("<", ID("i"), ENT("10")));
    return 0;
}
