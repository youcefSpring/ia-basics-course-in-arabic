/* Check (on x86-64) of the loops of exercise 6 of worksheet 3.
   Same algorithm as the 8086 code; in 64-bit mode LOOP uses RCX (hence mov ecx)
   and the array address is in RSI.
   gcc -Wall -masm=intel -O0 check_loops.c -o check_loops && ./check_loops */
#include <stdio.h>
#include <stdint.h>

uint16_t array[5] = {120, 45, 300, 7, 28};
uint8_t grades[6] = {12, 7, 15, 10, 9, 18};
uint8_t values[6] = {23, 67, 12, 89, 45, 3};
char source[] = "ARCHI$";
char destination[6];

int main(void)
{
    uint16_t sum, count, maximum, iterations;
    __asm__ volatile("lea rsi, array[rip]\n mov ecx, 5\n xor ax, ax\n"
                     "1: add ax, [rsi]\n add rsi, 2\n loop 1b\n mov %0, ax"
                     : "=r"(sum) :: "rax", "rcx", "rsi", "cc", "memory");
    __asm__ volatile("lea rsi, grades[rip]\n mov ecx, 6\n xor dx, dx\n"
                     "1: cmp byte ptr [rsi], 10\n jb 2f\n inc dl\n 2: inc rsi\n loop 1b\n mov %0, dx"
                     : "=r"(count) :: "rdx", "rcx", "rsi", "cc", "memory");
    __asm__ volatile("lea rsi, values[rip]\n xor ax, ax\n mov al, [rsi]\n mov ecx, 5\n"
                     "1: inc rsi\n cmp [rsi], al\n jbe 2f\n mov al, [rsi]\n 2: loop 1b\n mov %0, ax"
                     : "=r"(maximum) :: "rax", "rcx", "rsi", "cc", "memory");
    __asm__ volatile("lea rsi, source[rip]\n lea rdi, destination[rip]\n xor cx, cx\n"
                     "1: mov al, [rsi]\n mov [rdi], al\n inc rsi\n inc rdi\n inc cx\n cmp al, '$'\n jne 1b\n mov %0, cx"
                     : "=r"(iterations) :: "rax", "rcx", "rsi", "rdi", "cc", "memory");
    printf("sum = %u (%04Xh)\n", sum, sum);
    printf("grades >= 10: %u\n", count);
    printf("maximum = %u (%02Xh)\n", maximum, maximum);
    printf("copy: %.6s in %u iterations\n", destination, iterations);
    return 0;
}
