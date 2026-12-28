int Equilibree(const int *T, int i, int j) {    // question 1
    int s = 0;
    for (int k = i; k <= j; k++) s += T[k];     // a compte -1, b compte +1
    return s == 0;                              // autant de a que de b
}

int LongMaxDepuis(int n, const int *T, int i) { // question 2
    int s = 0, L = 0;
    for (int j = i; j < n; j++) {
        s += T[j];                              // somme de T[i..j]
        if (s == 0) L = j - i + 1;              // j avance : L ne fait que grandir
    }
    return L;
}

int LongMax(int n, const int *T) {              // question 3
    int L = 0;
    for (int i = 0; i < n; i++) {
        int l = LongMaxDepuis(n, T, i);
        if (l > L) L = l;
    }
    return L;
}
