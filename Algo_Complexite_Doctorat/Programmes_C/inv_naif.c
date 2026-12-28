long NbInversion1(int n, const int *T) {
    long nb = 0;
    for (int i = 0; i < n - 1; i++)
        for (int j = i + 1; j < n; j++)
            if (T[i] > T[j]) nb++;
    return nb;
}
