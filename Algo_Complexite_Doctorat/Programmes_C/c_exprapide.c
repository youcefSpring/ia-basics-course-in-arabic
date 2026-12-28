double Puiss(double x, unsigned n) {            // x^n
    if (n == 0) return 1;
    double y = Puiss(x, n / 2);                 // UN SEUL appel
    return n % 2 ? y * y * x : y * y;
}
