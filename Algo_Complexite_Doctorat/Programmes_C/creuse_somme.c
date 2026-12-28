typedef struct { int v, l, c; } Triplet;        // valeur, ligne, colonne

// A et B triés par ligne puis par colonne ; C : au plus k1 + k2 places
int SommeCreuse(const Triplet *A, int k1, const Triplet *B, int k2, Triplet *C) {
    int i = 0, j = 0, k = 0;
    while (i < k1 && j < k2) {
        int o = A[i].l != B[j].l ? A[i].l - B[j].l : A[i].c - B[j].c;
        if (o < 0) C[k++] = A[i++];             // la case n'est que dans A
        else if (o > 0) C[k++] = B[j++];        // la case n'est que dans B
        else {                                  // même case : on additionne
            int s = A[i].v + B[j].v;
            if (s != 0) C[k++] = (Triplet){s, A[i].l, A[i].c};
            i++; j++;
        }
    }
    while (i < k1) C[k++] = A[i++];             // on recopie ce qui reste
    while (j < k2) C[k++] = B[j++];
    return k;                                   // nombre d'éléments non nuls
}
