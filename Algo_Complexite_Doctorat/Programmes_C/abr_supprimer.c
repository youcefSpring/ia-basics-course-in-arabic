Noeud *Supprimer(Noeud *a, int x) {             // rend la racine
    if (a == NULL) return NULL;                 // x n'est pas dans l'arbre
    if (x < a->val) a->g = Supprimer(a->g, x);
    else if (x > a->val) a->d = Supprimer(a->d, x);
    else if (a->g == NULL || a->d == NULL) {    // zéro ou un fils
        Noeud *f = a->g ? a->g : a->d;
        free(a);
        return f;                               // le fils prend la place
    } else {                                    // deux fils
        Noeud *s = a->d;
        while (s->g != NULL) s = s->g;          // plus petit du côté droit
        a->val = s->val;                        // il remplace x
        a->d = Supprimer(a->d, s->val);         // on enlève l'ancien
    }
    return a;
}
