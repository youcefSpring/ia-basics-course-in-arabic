int compute(int x) {
    int factor = 4 * 2;       /* constant computable at compile time */
    int unused = x + 1;       /* never used: dead code */
    int product = x * factor;
    return product;
}
