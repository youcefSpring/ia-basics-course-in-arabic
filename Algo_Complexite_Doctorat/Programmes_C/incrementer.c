void Incrementer(int *T, int i) {               // premier appel : i = n - 1
    if (i < 0) return;                          // plus de bit : la retenue est perdue
    if (T[i] == 1) {
        T[i] = 0;                               // 1 + 1 = 10 : j'écris 0
        Incrementer(T, i - 1);                  // et je retiens 1
    } else {
        T[i] = 1;                               // 0 + 1 = 1 : plus de retenue
        for (int k = 0; k < i; k++) printf("%d", T[k]);     // bits inchangés
    }
    printf("%d", T[i]);                         // au retour : de gauche à droite
}
