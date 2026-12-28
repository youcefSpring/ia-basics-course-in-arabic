void INSERT(int *T, int *N, int x) {            // tas max dans T[0..N-1]
    int i = (*N)++;                             // première place libre
    while (i > 0 && T[(i - 1) / 2] < x) {       // père trop petit
        T[i] = T[(i - 1) / 2];                  // le père descend
        i = (i - 1) / 2;                        // on monte
    }
    T[i] = x;
}
