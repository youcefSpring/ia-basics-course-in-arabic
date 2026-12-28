void Crible(int n, bool *premier) {             // premier[0..n]
    for (int i = 0; i <= n; i++) premier[i] = i >= 2;
    for (int i = 2; i * i <= n; i++)
        if (premier[i])
            for (int j = i * i; j <= n; j += i) premier[j] = false;     // multiples de i
}
