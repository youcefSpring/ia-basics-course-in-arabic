#define N 1000                      // au plus N noeuds : -N < x < N
static int vu[2 * N], profmax[2 * N];

static void visite(Noeud *a, int x, int prof) {
    if (a == NULL) return;
    if (prof >= profmax[x + N]) {   // plus bas, ou même niveau mais plus à droite
        profmax[x + N] = prof;
        vu[x + N] = a->val;
    }
    visite(a->g, x - 1, prof + 1);
    visite(a->d, x + 1, prof + 1);
}

void VueParLeBas2(Noeud *A) {
    for (int i = 0; i < 2 * N; i++) profmax[i] = -1;    // -1 : colonne vide
    visite(A, 0, 0);
    for (int i = 0; i < 2 * N; i++)
        if (profmax[i] >= 0) printf("%d ", vu[i]);
}
