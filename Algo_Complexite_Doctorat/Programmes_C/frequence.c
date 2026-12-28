int position(char c) { return c - 'A'; }        // A -> 0, ..., Z -> 25

void Frequence26(int n, const char *T, int F[26]) {     // 26 parcours
    for (char c = 'A'; c <= 'Z'; c++) {
        F[position(c)] = 0;
        for (int i = 0; i < n; i++) if (T[i] == c) F[position(c)]++;
    }
}

void Frequence1(int n, const char *T, int F[26]) {      // un seul parcours
    for (int k = 0; k < 26; k++) F[k] = 0;
    for (int i = 0; i < n; i++) F[position(T[i])]++;
}
