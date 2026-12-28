void InfixeIteratif(Noeud *a) {
    Noeud *pile[1000];                          // assez grand pour la hauteur
    int h = 0;
    while (a != NULL || h > 0) {
        while (a != NULL) {                     // on descend à gauche
            pile[h++] = a;                      // le noeud attend son tour
            a = a->g;
        }
        a = pile[--h];                          // plus rien à gauche
        printf("%d ", a->val);                  // on visite
        a = a->d;                               // puis on passe à droite
    }
}
