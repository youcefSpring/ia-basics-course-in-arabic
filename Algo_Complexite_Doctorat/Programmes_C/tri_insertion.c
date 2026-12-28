void Tri_insertion1(int n, int *T) {
    for (int i = 1; i < n; i++) {
        int x = T[i];                       // l'élément à ranger
        int j = i;
        while (j > 0 && T[j - 1] > x) {     // plus grand que x : on le décale
            T[j] = T[j - 1];
            j--;
        }
        T[j] = x;                           // la place libre
    }
}
