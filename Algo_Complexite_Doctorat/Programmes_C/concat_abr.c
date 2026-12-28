// toutes les clés de A sont < aux clés de B
Noeud *AsousB(Noeud *A, Noeud *B) {             // A devient descendant gauche de B
    if (B == NULL) return A;
    Noeud *p = B;
    while (p->g != NULL) p = p->g;              // le minimum de B
    p->g = A;
    return B;
}

Noeud *BsousA(Noeud *A, Noeud *B) {             // B devient descendant droit de A
    if (A == NULL) return B;
    Noeud *p = A;
    while (p->d != NULL) p = p->d;              // le maximum de A
    p->d = B;
    return A;
}
