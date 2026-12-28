typedef struct { int val, x, prof; } Info;          // valeur, abscisse, profondeur
typedef struct { Info t[1000]; int n; } File;       // on ajoute toujours à la fin

void CreerFile(Noeud *a, int x, int prof, File *F) {
    if (a == NULL) return;
    F->t[F->n++] = (Info){a->val, x, prof};         // racine d'abord : préfixé
    CreerFile(a->g, x - 1, prof + 1, F);
    CreerFile(a->d, x + 1, prof + 1, F);
}
// premier appel : F.n = 0;  CreerFile(A, 0, 0, &F);
