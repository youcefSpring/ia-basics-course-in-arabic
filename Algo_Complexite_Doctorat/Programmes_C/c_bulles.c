void TriBulles(int n, int *T) {
    bool echange = true;
    for (int fin = n - 1; fin > 0 && echange; fin--) {
        echange = false;
        for (int j = 0; j < fin; j++)
            if (T[j] > T[j + 1]) {
                int t = T[j]; T[j] = T[j + 1]; T[j + 1] = t;
                echange = true;                 // il reste peut-être du désordre
            }
    }
}
