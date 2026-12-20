#include <stdio.h>

typedef enum { NOMBRE, PLUS, FOIS } TypeJeton;

typedef struct {
    TypeJeton type;
    int       valeur;   /* utile seulement si type == NOMBRE */
} Jeton;

const char *nom_du_type(TypeJeton type) {
    switch (type) {
        case NOMBRE: return "NOMBRE";
        case PLUS:   return "PLUS";
        case FOIS:   return "FOIS";
    }
    return "?";
}

int main(void) {
    Jeton jetons[3] = { {NOMBRE, 7}, {PLUS, 0}, {NOMBRE, 3} };
    for (int numero = 0; numero < 3; numero++)
        printf("%s ", nom_du_type(jetons[numero].type));
    printf("\n");
    return 0;
}
