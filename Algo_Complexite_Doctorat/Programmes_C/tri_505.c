void Tri505(Maillon *L) {                       // valeurs : -5, 0 ou 5
    int nb[3] = {0, 0, 0};
    for (Maillon *p = L; p != NULL; p = p->suiv)
        nb[(p->val + 5) / 5]++;                 // -5 -> 0, 0 -> 1, 5 -> 2
    int k = 0;
    for (Maillon *p = L; p != NULL; p = p->suiv) {
        while (nb[k] == 0) k++;                 // cette valeur est épuisée
        p->val = 5 * k - 5;
        nb[k]--;
    }
}
