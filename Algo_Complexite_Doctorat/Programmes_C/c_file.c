#define MAX 8                                   // taille du tableau
typedef struct { int t[MAX]; int tete, nb; } FileC;     // tête, nombre d'éléments

bool Enfiler(FileC *f, int x) {
    if (f->nb == MAX) return false;             // pleine
    f->t[(f->tete + f->nb) % MAX] = x;          // après le dernier, en tournant
    f->nb++;
    return true;
}

bool Defiler(FileC *f, int *x) {
    if (f->nb == 0) return false;               // vide
    *x = f->t[f->tete];
    f->tete = (f->tete + 1) % MAX;              // la case suivante, en tournant
    f->nb--;
    return true;
}
