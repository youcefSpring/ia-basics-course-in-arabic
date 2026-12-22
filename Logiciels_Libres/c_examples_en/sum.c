#include <stdio.h>

int main(void)
{
    int td_grade = 12;                     // the tutorial grade
    int exam_grade = 14;                   // the exam grade
    int sum = td_grade + exam_grade;       // 12 + 14

    printf("Hello, I am a program!\n");
    printf("Sum of the grades: %d\n", sum);
    printf("Average: %d\n", sum / 2);
    return 0;
}
