#include <stdio.h>
#include <pthread.h>
#define NB_FILS 1
#define LIMITE 400000000L

long sommes_partielles[NB_FILS];

void *calculer(void *argument) {
    long numero = (long)argument;
    long debut = numero * (LIMITE / NB_FILS);
    long fin = debut + LIMITE / NB_FILS;
    long somme = 0;
    for (long valeur = debut; valeur < fin; valeur++)
        somme += valeur % 7;
    sommes_partielles[numero] = somme;
    return NULL;
}

int main(void) {
    pthread_t fils[NB_FILS];
    for (long numero = 0; numero < NB_FILS; numero++)      /* un fil par cœur */
        pthread_create(&fils[numero], NULL, calculer, (void *)numero);
    long total = 0;
    for (long numero = 0; numero < NB_FILS; numero++) {
        pthread_join(fils[numero], NULL);                   /* attendre la fin */
        total += sommes_partielles[numero];
    }
    printf("total = %ld\n", total);
    return 0;
}
