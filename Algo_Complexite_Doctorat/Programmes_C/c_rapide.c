void TriRapide(int *T, int g, int d) {
    if (g >= d) return;
    int pivot = T[d], p = g;                    // T[g..p-1] : les plus petits que pivot
    for (int j = g; j < d; j++)
        if (T[j] < pivot) { int t = T[j]; T[j] = T[p]; T[p] = t; p++; }
    T[d] = T[p]; T[p] = pivot;                  // le pivot est à sa place définitive
    TriRapide(T, g, p - 1);
    TriRapide(T, p + 1, d);
}
