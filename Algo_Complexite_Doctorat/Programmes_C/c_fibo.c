long Fib(int n) {                               // naïf : recalcule sans arrêt
    return n < 2 ? n : Fib(n - 1) + Fib(n - 2);
}

long FibDyn(int n) {                            // on garde les deux derniers
    long a = 0, b = 1;                          // F(0) et F(1)
    for (int i = 0; i < n; i++) { long c = a + b; a = b; b = c; }
    return a;
}
