long Eau(int n, const int *T) {
    int g = 0, d = n - 1, mg = 0, md = 0;       // mg, md : plus hauts murs vus
    long eau = 0;
    while (g < d) {
        if (T[g] < T[d]) {                      // le mur de gauche décide
            if (T[g] > mg) mg = T[g];
            eau += mg - T[g];
            g++;
        } else {                                // le mur de droite décide
            if (T[d] > md) md = T[d];
            eau += md - T[d];
            d--;
        }
    }
    return eau;
}
