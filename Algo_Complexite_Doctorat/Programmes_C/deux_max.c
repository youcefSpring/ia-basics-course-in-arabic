void DeuxMax(int n, const int *T, int *m1, int *m2) {   // n >= 2
    *m1 = T[0]; *m2 = T[1];
    if (*m2 > *m1) { *m1 = T[1]; *m2 = T[0]; }
    for (int i = 2; i < n; i++)
        if (T[i] > *m1) { *m2 = *m1; *m1 = T[i]; }      // nouveau premier
        else if (T[i] > *m2) *m2 = T[i];                // nouveau deuxième
}
