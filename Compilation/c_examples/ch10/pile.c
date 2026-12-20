#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ===== 1. Le jeu d'instructions de la machine a pile ===== */
typedef enum { PUSH, LOAD, STORE, ADD, SUB, MUL, LT, JZ, JMP, HALT } CodeOp;
const char *mnemoniques[] = { "PUSH", "LOAD", "STORE", "ADD", "SUB", "MUL",
                              "LT", "JZ", "JMP", "HALT" };

typedef struct { CodeOp code; int argument; } Instruction;

Instruction programme[200];
int nb_instructions = 0;

int emettre(CodeOp code, int argument) {   /* renvoie l'indice de l'instruction */
    programme[nb_instructions].code = code;
    programme[nb_instructions].argument = argument;
    return nb_instructions++;
}

/* ===== 2. La table des variables : nom -> case memoire ===== */
const char *variables[26];
int nb_variables = 0;

int case_de(const char *nom) {
    for (int k = 0; k < nb_variables; k++)
        if (strcmp(variables[k], nom) == 0) return k;
    variables[nb_variables] = nom;
    return nb_variables++;
}

/* ===== 3. Un petit AST ===== */
typedef enum { NUM, VAR, OP, AFF, TANTQUE, SEQ } Genre;
typedef struct Noeud {
    Genre genre; int valeur; const char *nom; char operateur;
    struct Noeud *gauche, *droite;
} Noeud;

Noeud *creer(Genre genre, int valeur, const char *nom, char operateur,
             Noeud *gauche, Noeud *droite) {
    Noeud *noeud = malloc(sizeof(Noeud));
    noeud->genre = genre; noeud->valeur = valeur; noeud->nom = nom;
    noeud->operateur = operateur; noeud->gauche = gauche; noeud->droite = droite;
    return noeud;
}
#define NOMBRE(v)          creer(NUM, v, NULL, 0, NULL, NULL)
#define VARIABLE(nom)      creer(VAR, 0, nom, 0, NULL, NULL)
#define OPER(op, g, d)     creer(OP, 0, NULL, op, g, d)
#define AFFECTER(nom, e)   creer(AFF, 0, nom, 0, NULL, e)
#define TANT_QUE(c, corps) creer(TANTQUE, 0, NULL, 0, c, corps)
#define SUITE(i1, i2)      creer(SEQ, 0, NULL, 0, i1, i2)

/* ===== 4. Le generateur : AST -> code de la machine a pile ===== */
void generer(Noeud *noeud) {
    switch (noeud->genre) {
    case NUM: emettre(PUSH, noeud->valeur); break;
    case VAR: emettre(LOAD, case_de(noeud->nom)); break;
    case OP:
        generer(noeud->gauche);              /* les deux operandes sur la pile */
        generer(noeud->droite);
        emettre(noeud->operateur == '+' ? ADD : noeud->operateur == '-' ? SUB :
                noeud->operateur == '*' ? MUL : LT, 0);
        break;
    case AFF: generer(noeud->droite); emettre(STORE, case_de(noeud->nom)); break;
    case SEQ: generer(noeud->gauche); generer(noeud->droite); break;
    case TANTQUE: {
        int debut = nb_instructions;
        generer(noeud->gauche);
        int saut = emettre(JZ, -1);          /* cible encore inconnue */
        generer(noeud->droite);
        emettre(JMP, debut);
        programme[saut].argument = nb_instructions;   /* reprise arriere */
        break;
    }
    }
}

/* ===== 5. L'interpreteur de la machine ===== */
void executer(int *memoire) {
    int pile[100], sommet = 0, compteur = 0;   /* compteur = instruction suivante */
    for (;;) {
        Instruction instr = programme[compteur++];
        switch (instr.code) {
        case PUSH:  pile[sommet++] = instr.argument; break;
        case LOAD:  pile[sommet++] = memoire[instr.argument]; break;
        case STORE: memoire[instr.argument] = pile[--sommet]; break;
        case ADD:   sommet--; pile[sommet-1] = pile[sommet-1] + pile[sommet]; break;
        case SUB:   sommet--; pile[sommet-1] = pile[sommet-1] - pile[sommet]; break;
        case MUL:   sommet--; pile[sommet-1] = pile[sommet-1] * pile[sommet]; break;
        case LT:    sommet--; pile[sommet-1] = pile[sommet-1] < pile[sommet]; break;
        case JZ:    if (pile[--sommet] == 0) compteur = instr.argument; break;
        case JMP:   compteur = instr.argument; break;
        case HALT:  return;
        }
    }
}

void lister(void) {
    for (int k = 0; k < nb_instructions; k++) {
        Instruction instr = programme[k];
        printf("%2d  %-5s", k, mnemoniques[instr.code]);
        if (instr.code == LOAD || instr.code == STORE)
            printf(" %s", variables[instr.argument]);
        else if (instr.code == PUSH || instr.code == JZ || instr.code == JMP)
            printf(" %d", instr.argument);
        printf("\n");
    }
}

int main(void) {
    /* somme = 0; i = 1; while (i < 6) { somme = somme + i * i; i = i + 1; } */
    Noeud *source =
        SUITE(AFFECTER("somme", NOMBRE(0)),
        SUITE(AFFECTER("i", NOMBRE(1)),
              TANT_QUE(OPER('<', VARIABLE("i"), NOMBRE(6)),
                       SUITE(AFFECTER("somme", OPER('+', VARIABLE("somme"),
                                        OPER('*', VARIABLE("i"), VARIABLE("i")))),
                             AFFECTER("i", OPER('+', VARIABLE("i"), NOMBRE(1)))))));
    generer(source);
    emettre(HALT, 0);
    lister();

    int memoire[26] = {0};
    executer(memoire);
    printf("somme = %d\n", memoire[case_de("somme")]);
    return 0;
}
