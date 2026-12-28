void Tri_insertion3(int *T, int p) {        // trie les p premières cases
    if (p <= 1) return;
    Tri_insertion3(T, p - 1);               // les p-1 premières sont triées
    for (int k = p - 1; k > 0 && T[k - 1] > T[k]; k--) {
        int t = T[k - 1]; T[k - 1] = T[k]; T[k] = t;    // on fait descendre T[p-1]
    }
}
