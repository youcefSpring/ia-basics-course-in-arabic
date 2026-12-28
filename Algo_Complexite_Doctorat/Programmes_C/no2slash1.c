int no2slash1(char *T, int n) {             // rend la nouvelle longueur
    int x = 1;
    while (x < n) {
        if (T[x - 1] == '/' && T[x] == '/') {
            for (int y = x + 1; y < n; y++) T[y - 1] = T[y];    // tout décaler
            n--;
        } else x++;
    }
    return n;
}
