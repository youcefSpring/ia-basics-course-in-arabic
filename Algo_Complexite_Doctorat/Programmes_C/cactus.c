typedef struct pile_node {
    int bloc;                                   // numéro du bloc
    struct pile_node *pere;                     // vers le bloc englobant
} pile_node;

pile_node *pile_ptr = NULL;                     // bloc courant (le sommet)

void empiler(pile_node *n) {                    // on entre dans un bloc
    n->pere = pile_ptr;                         // le bloc courant est son père
    pile_ptr = n;
}

pile_node *depiler(void) {                      // on sort du bloc
    pile_node *n = pile_ptr;
    if (n != NULL) pile_ptr = n->pere;          // retour au bloc englobant
    return n;                                   // surtout pas de free !
}
