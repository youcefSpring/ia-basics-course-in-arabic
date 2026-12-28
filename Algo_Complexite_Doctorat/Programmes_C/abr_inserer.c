Noeud *Inserer(Noeud *a, int x) {               // rend la racine
    if (a == NULL) {                            // place trouvée : on crée le noeud
        Noeud *n = malloc(sizeof *n);
        n->val = x; n->g = n->d = NULL;
        return n;
    }
    if (x < a->val) a->g = Inserer(a->g, x);
    else if (x > a->val) a->d = Inserer(a->d, x);
    return a;                                   // x déjà présent : rien à faire
}
