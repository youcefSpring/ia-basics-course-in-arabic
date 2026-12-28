void Croissant(Noeud *a) {
    if (a == NULL) return;
    Croissant(a->g);
    printf("%d ", a->val);
    Croissant(a->d);
}

void Decroissant(Noeud *a) {                    // on échange gauche et droite
    if (a == NULL) return;
    Decroissant(a->d);
    printf("%d ", a->val);
    Decroissant(a->g);
}
