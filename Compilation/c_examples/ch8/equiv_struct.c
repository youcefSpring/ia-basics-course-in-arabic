#include <stdio.h>
typedef enum { INT, FLOAT, CHAR, POINTEUR, TABLEAU, FONCTION } Constructeur;

typedef struct TypeExpr {
    Constructeur constructeur;     /* type de base ou constructeur */
    int taille;                    /* nombre de cases si TABLEAU   */
    struct TypeExpr *sous_type;    /* element, cible ou parametre  */
    struct TypeExpr *type_resultat; /* resultat d'une FONCTION   */
} TypeExpr;

/* rend 1 si type1 et type2 ont la meme structure */
int equivalent(TypeExpr *type1, TypeExpr *type2) {
    /* constructeurs differents */
    if (type1->constructeur != type2->constructeur) return 0;
    switch (type1->constructeur) {
    case INT: case FLOAT: case CHAR:
        return 1;  /* meme type de base */
    case POINTEUR:
        return equivalent(type1->sous_type, type2->sous_type);
    case TABLEAU:
        return type1->taille == type2->taille
            && equivalent(type1->sous_type, type2->sous_type);
    case FONCTION:
        return equivalent(type1->sous_type, type2->sous_type)
            && equivalent(type1->type_resultat, type2->type_resultat);
    }
    return 0;
}
int main(void){
  TypeExpr type_int={INT,0,0,0}, type_char={CHAR,0,0,0};
  TypeExpr ptr_int1 = {POINTEUR, 0, &type_int, 0};
  TypeExpr ptr_int2 = {POINTEUR, 0, &type_int, 0};
  TypeExpr ptr_char = {POINTEUR, 0, &type_char, 0};
  printf("%d %d\n", equivalent(&ptr_int1, &ptr_int2),
                   equivalent(&ptr_int1, &ptr_char));
  return 0;
}
