bool BienParenthese(const char *s) {
    char pile[1000]; int h = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        char c = s[i];
        if (c == '(' || c == '[' || c == '{') pile[h++] = c;    // elle attend
        else if (c == ')' || c == ']' || c == '}') {
            if (h == 0) return false;              // rien à fermer
            char o = pile[--h];                    // la dernière ouverte
            if (c == ')' && o != '(') return false; // mauvais couple
            if (c == ']' && o != '[') return false;
            if (c == '}' && o != '{') return false;
        }
    }
    return h == 0;                              // tout doit être refermé
}
