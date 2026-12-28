int priorite(char op) {
    if (op == '^') return 3;
    if (op == '*' || op == '/') return 2;
    return 1;                                   // + et -
}

// l'opérateur s, au sommet de la pile, doit-il sortir avant d'empiler op ?
bool sort_avant(char s, char op) {
    if (op == '^') return priorite(s) > 3;      // ^ se lit de droite à gauche
    return priorite(s) >= priorite(op);         // les autres : de gauche à droite
}

void VersPostfixe(const char *e, char *res) {
    char pile[100];
    int h = 0, k = 0;                           // hauteur de la pile, taille de res
    for (int i = 0; e[i] != '\0'; i++) {
        char c = e[i];
        if (c >= 'A' && c <= 'Z') res[k++] = c; // une lettre : on l'écrit
        else {                                  // un opérateur : il attend dans la pile
            while (h > 0 && sort_avant(pile[h - 1], c)) res[k++] = pile[--h];
            pile[h++] = c;
        }
    }
    while (h > 0) res[k++] = pile[--h];         // on vide la pile
    res[k] = '\0';
}
