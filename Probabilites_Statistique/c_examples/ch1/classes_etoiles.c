#include <stdio.h>

#define NB_NOTES 40
#define NB_CLASSES 5
#define AMPLITUDE 4.0   /* classes [0,4[ [4,8[ ... [16,20] */

int main(void)
{
    double notes[NB_NOTES] = {
        10, 12, 5, 14, 9, 2.5, 13.5, 16, 11.5, 6.5,
        8.5, 15, 10.5, 7, 17.5, 11, 12.5, 3, 9.5, 4.5,
        13, 8, 18, 10, 14.5, 7.5, 11.75, 15.5, 1.5, 9.25,
        19, 6, 12.25, 10.25, 5.5, 13.75, 11, 20, 8.75, 14.25};
    int effectif[NB_CLASSES] = {0};
    int i, j, classe;

    for (i = 0; i < NB_NOTES; i++) {
        classe = (int)(notes[i] / AMPLITUDE);   /* 9.5 / 4 -> 2 */
        if (classe == NB_CLASSES)               /* la note 20 */
            classe = NB_CLASSES - 1;            /* va dans [16,20] */
        effectif[classe]++;
    }

    /* diagramme en barres horizontal : une étoile = un étudiant */
    for (i = 0; i < NB_CLASSES; i++) {
        char fin = (i == NB_CLASSES - 1) ? ']' : '[';
        printf("[%2.0f,%2.0f%c %2d | ", i * AMPLITUDE,
               (i + 1) * AMPLITUDE, fin, effectif[i]);
        for (j = 0; j < effectif[i]; j++)
            printf("*");
        printf("\n");
    }
    return 0;
}
