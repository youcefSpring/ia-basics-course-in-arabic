#include <stdio.h>

#define NB_GRADES 40
#define NB_CLASSES 5
#define WIDTH 4.0   /* classes [0,4[ [4,8[ ... [16,20] */

int main(void)
{
    double grades[NB_GRADES] = {
        10, 12, 5, 14, 9, 2.5, 13.5, 16, 11.5, 6.5,
        8.5, 15, 10.5, 7, 17.5, 11, 12.5, 3, 9.5, 4.5,
        13, 8, 18, 10, 14.5, 7.5, 11.75, 15.5, 1.5, 9.25,
        19, 6, 12.25, 10.25, 5.5, 13.75, 11, 20, 8.75, 14.25};
    int count[NB_CLASSES] = {0};
    int i, j, cls;

    for (i = 0; i < NB_GRADES; i++) {
        cls = (int)(grades[i] / WIDTH);   /* 9.5 / 4 -> 2 */
        if (cls == NB_CLASSES)            /* the grade 20 */
            cls = NB_CLASSES - 1;         /* goes into [16,20] */
        count[cls]++;
    }

    /* horizontal bar chart: one star = one student */
    for (i = 0; i < NB_CLASSES; i++) {
        char end = (i == NB_CLASSES - 1) ? ']' : '[';
        printf("[%2.0f,%2.0f%c %2d | ", i * WIDTH,
               (i + 1) * WIDTH, end, count[i]);
        for (j = 0; j < count[i]; j++)
            printf("*");
        printf("\n");
    }
    return 0;
}
