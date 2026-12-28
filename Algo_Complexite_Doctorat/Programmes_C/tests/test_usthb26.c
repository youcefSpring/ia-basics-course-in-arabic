#include "outils.h"
#include "../ex26_split.c"
#include "../ex26_reorganise.c"
#include "../ex26_file.c"
#include "../ex26_vue.c"
#include "../ex26_vue2.c"
static long T(int n,int m){ return m==0?n : n==0?m : T(n/4,m/2)+1; }
static int bfs(Noeud *a,int *out){ // référence : parcours par niveau, le dernier écrase
    Noeud *q[1000]; int x[1000],p=0,f=0; static int v[2000]; static bool ok[2000]; memset(ok,0,sizeof ok);
    q[f]=a; x[f++]=0; while(p<f){ Noeud *n=q[p]; int c=x[p++]; v[c+1000]=n->val; ok[c+1000]=true; if(n->g){q[f]=n->g;x[f++]=c-1;} if(n->d){q[f]=n->d;x[f++]=c+1;} }
    int k=0; for(int i=0;i<2000;i++) if(ok[i]) out[k++]=v[i]; return k; }
static Noeud *hasard(int n){ static int c; if(n==0) return NULL; int g=rand()%n; int v=++c; Noeud *a=hasard(g); return nd(v,a,hasard(n-1-g)); }
static void compare(Noeud *A){ int r[1000],k=bfs(A,r); char att[8000]="",*p=att; for(int i=0;i<k;i++) p+=sprintf(p,"%d ",r[i]);
    for(int v=0;v<2;v++){ FILE *s=stdout; char b[8000]={0}; stdout=fmemopen(b,sizeof b,"w"); v?VueParLeBas2(A):VueParLeBas(A); fclose(stdout); stdout=s; assert(!strcmp(b,att)); } }
int main(void){
    for(int n=1;n<12;n++){ int t[12],r[12]; for(int i=0;i<n;i++) t[i]=i; for(int i=0,a=0,b=n-1;i<n;i++) r[i]=i%2?b--:a++;
        Maillon *l=liste(n,t),*b; Split(l,&b); int na=0,nb=0; for(Maillon*q=l;q;q=q->suiv)na++; for(Maillon*q=b;q;q=q->suiv)nb++; assert(na+nb==n&&(na==nb||na==nb+1));
        l=liste(n,t); Reorganise(l); assert(egale(l,n,r)); }
    Noeud *A=nd(15,nd(2,nd(16,0,0),nd(23,nd(5,0,0),0)),nd(8,nd(6,0,nd(17,0,0)),nd(9,nd(42,0,0),0)));
    int r[10]; int k=bfs(A,r); int att[]={16,5,6,42,9}; assert(k==5); for(int i=0;i<5;i++) assert(r[i]==att[i]); compare(A);
    for(int e=0;e<200;e++) compare(hasard(1+rand()%60));
    for(int n=1;n<3000;n+=7) for(int m=1;m<3000;m+=11){ double b=log2(fmin(sqrt(n),m))+2+m/sqrt(n)+(double)n/m/m; assert(T(n,m)<=b+1e-9); }
    for(int n=1;n<300;n++){ long S=0; for(int k=1;k<=n;k+=5) S+=(long)n*n; assert(S==(long)n*n*((n+4)/5)); S=0; for(int k=1;k<=n;k*=2) S+=n; assert(S==(long)n*((int)floor(log2(n))+1)); }
}
