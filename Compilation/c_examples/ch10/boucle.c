int somme(int n, int k) {
    int s = 0;
    for (int i = 0; i < n; i++)
        s = s + i * (k * k);   /* k * k ne change pas dans la boucle */
    return s;
}
