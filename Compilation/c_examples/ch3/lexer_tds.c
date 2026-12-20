#include <stdio.h>
#include <ctype.h>
#include <string.h>

/* ---------- 1. Les unites lexicales ---------- */
typedef enum {
    MC_INT, MC_IF, MC_ELSE, MC_WHILE, MC_RETURN,   /* mots-cles     */
    ID, NB,                                        /* id et nombres */
    AFFECT, EGAL, DIFF, INF, INFEG, SUP, SUPEG,    /* = == != < <= > >= */
    PLUS, MOINS, FOIS, DIV,
    PARG, PARD, ACCG, ACCD, PV,                    /* ( ) { } ;     */
    FIN, ERREUR
} Unite;

const char *NOMS[] = {
    "MC_INT", "MC_IF", "MC_ELSE", "MC_WHILE", "MC_RETURN",
    "ID", "NB",
    "AFFECT", "EGAL", "DIFF", "INF", "INFEG", "SUP", "SUPEG",
    "PLUS", "MOINS", "FOIS", "DIV",
    "PARG", "PARD", "ACCG", "ACCD", "PV",
    "FIN", "ERREUR"
};

typedef struct {
    Unite unite;
    char  lexeme[64];
    int   ligne;
} Jeton;

/* ---------- 2. Table des mots-cles ---------- */
struct { const char *mot; Unite unite; } MOTS_CLES[] = {
    {"int", MC_INT}, {"if", MC_IF}, {"else", MC_ELSE},
    {"while", MC_WHILE}, {"return", MC_RETURN}
};

Unite mot_cle_ou_id(const char *lexeme) {
    for (int i = 0; i < 5; i++)
        if (strcmp(MOTS_CLES[i].mot, lexeme) == 0) return MOTS_CLES[i].unite;
    return ID;
}

/* ---------- 3. L'analyseur ---------- */
const char *curseur;     /* curseur dans le texte source */
int ligne = 1;

Jeton suivant(void) {
    Jeton jeton;
    /* a) sauter les blancs et les commentaires */
    for (;;) {
        if (*curseur == '\n') { ligne++; curseur++; }
        else if (isspace(*curseur)) curseur++;
        else if (curseur[0] == '/' && curseur[1] == '/') {          /* // ...   */
            while (*curseur != '\n' && *curseur != '\0') curseur++;
        }
        else if (curseur[0] == '/' && curseur[1] == '*') {          /* ... */
            curseur += 2;
            while (*curseur != '\0' && !(curseur[0] == '*' && curseur[1] == '/')) {
                if (*curseur == '\n') ligne++;
                curseur++;
            }
            if (*curseur != '\0') curseur += 2;
        }
        else break;
    }
    jeton.ligne = ligne;
    const char *debut = curseur;

    /* b) fin du texte */
    if (*curseur == '\0') {
        jeton.unite = FIN; strcpy(jeton.lexeme, "EOF");
        return jeton;
    }

    /* c) identificateur ou mot-cle : lettre (lettre|chiffre|_)* */
    if (isalpha(*curseur) || *curseur == '_') {
        while (isalnum(*curseur) || *curseur == '_') curseur++;
        int longueur = curseur - debut;
        strncpy(jeton.lexeme, debut, longueur); jeton.lexeme[longueur] = '\0';
        jeton.unite = mot_cle_ou_id(jeton.lexeme);
        return jeton;
    }

    /* d) nombre entier : chiffre+ */
    if (isdigit(*curseur)) {
        while (isdigit(*curseur)) curseur++;
        int longueur = curseur - debut;
        strncpy(jeton.lexeme, debut, longueur); jeton.lexeme[longueur] = '\0';
        jeton.unite = NB;
        return jeton;
    }

    /* e) operateurs : on regarde parfois le caractere suivant */
    char caractere = *curseur++;
    jeton.lexeme[0] = caractere; jeton.lexeme[1] = '\0';
    switch (caractere) {
        case '=': if (*curseur == '=') {
                      curseur++; strcpy(jeton.lexeme, "=="); jeton.unite = EGAL;
                  }
                  else jeton.unite = AFFECT;
                  break;
        case '<': if (*curseur == '=') {
                      curseur++; strcpy(jeton.lexeme, "<="); jeton.unite = INFEG;
                  }
                  else jeton.unite = INF;
                  break;
        case '>': if (*curseur == '=') {
                      curseur++; strcpy(jeton.lexeme, ">="); jeton.unite = SUPEG;
                  }
                  else jeton.unite = SUP;
                  break;
        case '!': if (*curseur == '=') {
                      curseur++; strcpy(jeton.lexeme, "!="); jeton.unite = DIFF;
                  }
                  else jeton.unite = ERREUR;
                  break;
        case '+': jeton.unite = PLUS;  break;
        case '-': jeton.unite = MOINS; break;
        case '*': jeton.unite = FOIS;  break;
        case '/': jeton.unite = DIV;   break;
        case '(': jeton.unite = PARG;  break;
        case ')': jeton.unite = PARD;  break;
        case '{': jeton.unite = ACCG;  break;
        case '}': jeton.unite = ACCD;  break;
        case ';': jeton.unite = PV;    break;
        default:  jeton.unite = ERREUR;
    }
    return jeton;
}

/* ---------- 4. Table des symboles ---------- */
char TDS[100][64];
int nb_symboles = 0;

int inserer(const char *nom) {           /* renvoie le numero (1, 2, ...) */
    for (int i = 0; i < nb_symboles; i++)
        if (strcmp(TDS[i], nom) == 0) return i + 1;
    strcpy(TDS[nb_symboles], nom);
    return ++nb_symboles;
}

int main(void) {
    curseur = "somme = 0; indice = 1;\n"
              "while (indice <= limite) {\n"
              "    somme = somme + indice; indice = indice + 1; }\n";
    Jeton jeton;
        for (jeton = suivant(); jeton.unite != FIN; jeton = suivant()) {
        if (jeton.unite == ID)      printf("<ID,%d> ", inserer(jeton.lexeme));
        else if (jeton.unite == NB) printf("<NB,%s> ", jeton.lexeme);
        else                    printf("<%s> ", jeton.lexeme);
        if (jeton.unite == PV || jeton.unite == ACCG) printf("\n");
    }
    printf("\nTable des symboles :\n");
    for (int i = 0; i < nb_symboles; i++)
        printf("  %d : %s\n", i + 1, TDS[i]);
    return 0;
}
