// Petites fonctions pour les tests (jamais montrées dans les PDF)
#include <assert.h>
#include <string.h>
#include <math.h>
#include <limits.h>
#include "../types.h"
static inline Maillon *liste(int n, const int *t){ Maillon *l=NULL; for(int i=n-1;i>=0;i--){ Maillon *m=malloc(sizeof *m); m->val=t[i]; m->suiv=l; l=m;} return l; }
static inline bool egale(Maillon *l, int n, const int *t){ for(int i=0;i<n;i++,l=l->suiv) if(!l||l->val!=t[i]) return false; return l==NULL; }
static inline void libere(Maillon *l){ while(l){ Maillon *s=l->suiv; free(l); l=s; } }
static inline Noeud *nd(int v, Noeud *g, Noeud *d){ Noeud *a=malloc(sizeof *a); a->val=v; a->g=g; a->d=d; return a; }
static inline void libere_a(Noeud *a){ if(a){ libere_a(a->g); libere_a(a->d); free(a);} }
static inline bool trie(int n, const int *t){ for(int i=1;i<n;i++) if(t[i-1]>t[i]) return false; return true; }
