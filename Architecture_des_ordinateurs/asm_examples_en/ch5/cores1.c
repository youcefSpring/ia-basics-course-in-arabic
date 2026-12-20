#include <stdio.h>
#include <pthread.h>
#define NUM_THREADS 1
#define LIMIT 400000000L

long partial_sums[NUM_THREADS];

void *compute(void *argument) {
    long index = (long)argument;
    long start = index * (LIMIT / NUM_THREADS);
    long end = start + LIMIT / NUM_THREADS;
    long sum = 0;
    for (long value = start; value < end; value++)
        sum += value % 7;
    partial_sums[index] = sum;
    return NULL;
}

int main(void) {
    pthread_t threads[NUM_THREADS];
    for (long index = 0; index < NUM_THREADS; index++)     /* one thread per core */
        pthread_create(&threads[index], NULL, compute, (void *)index);
    long total = 0;
    for (long index = 0; index < NUM_THREADS; index++) {
        pthread_join(threads[index], NULL);                 /* wait for the end */
        total += partial_sums[index];
    }
    printf("total = %ld\n", total);
    return 0;
}
