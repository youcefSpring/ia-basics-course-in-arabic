long C(int n) {
    if (n <= 1) return 1;
    long s = 0;
    for (int i = 0; i <= n - 1; i++)
        s += C(i) * C(n - i - 1);               // une multiplication par tour
    return s;
}
