#include <stdio.h>

void echanger(int *premier, int *second) {
    int temporaire = *premier;
    *premier = *second;
    *second = temporaire;
}

int main(void) {
    int gauche = 3, droite = 7;
    echanger(&gauche, &droite);
    printf("gauche = %d, droite = %d\n", gauche, droite);
    return 0;
}
