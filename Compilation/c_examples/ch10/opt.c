int calcul(int x) {
    int facteur = 4 * 2;      /* constante calculable a la compilation */
    int inutile = x + 1;      /* jamais utilisee : code mort */
    int produit = x * facteur;
    return produit;
}
