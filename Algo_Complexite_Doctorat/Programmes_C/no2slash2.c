int no2slash2(char *T, int n) {
    int x = 0, y = 0;                       // x lit, y écrit
    while (x < n) {
        T[y] = T[x];
        if (T[y] == '/')
            while (x < n && T[x] == '/') x++;   // on saute tous les / qui suivent
        else x++;
        y++;
    }
    return y;                               // jamais deux / à la suite
}
