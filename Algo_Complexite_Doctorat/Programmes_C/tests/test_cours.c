#include "outils.h"
#include "../c_dicho.c"
#include "../c_pointfixe.c"
#include "../c_selection.c"
#include "../c_bulles.c"
#include "../c_rapide.c"
#include "../c_comptage.c"
#include "../c_maxmin.c"
#include "../c_majorite.c"
#include "../c_parentheses.c"
#include "../c_file.c"
#include "../c_fusion_listes.c"
#include "../c_arbre.c"
#include "../c_estabr.c"
#include "../c_bfs.c"
#include "../c_fibo.c"
#include "../c_sac.c"
#include "../c_reines.c"
#include "../c_crible.c"
#include "../c_exprapide.c"
#include "../tri_insertion.c"
#include "../abr_inserer.c"
int main(void){
  for(int e=0;e<3000;e++){ int n=1+rand()%12,a[20],b[20],c[20],d[20],s[20]; for(int i=0;i<n;i++) a[i]=b[i]=c[i]=d[i]=s[i]=rand()%8; Tri_insertion1(n,s); TriSelection(n,a);TriBulles(n,b);TriRapide(c,0,n-1);int r[20];memcpy(r,d,n*4);TriComptage(n,d,8);
    assert(!memcmp(a,s,n*4)&&!memcmp(b,s,n*4)&&!memcmp(c,s,n*4)&&!memcmp(d,s,n*4)); for(int x=-1;x<9;x++){int p=Dicho(n,s,x),in=0;for(int i=0;i<n;i++)in|=s[i]==x;assert((p>=0)==in&&(p<0||s[p]==x));}
    int mx,mn; MaxMin(r,0,n-1,&mx,&mn); assert(mx==s[n-1]&&mn==s[0]); int q; for(int i=0;i<n;i++) r[i]=rand()%2; bool ok=Majoritaire(r,0,n-1,&q); int u=0; for(int i=0;i<n;i++)u+=r[i]; assert(ok==(2*u!=n)&&(!ok||q==(2*u>n)));
    int T[21],v=-6; T[0]=0; for(int i=1;i<=n;i++){v+=1+rand()%3;T[i]=v;} int pf=PointFixe(n,T),ex=0; for(int i=1;i<=n;i++)ex|=T[i]==i; assert(!!pf==ex&&(!pf||T[pf]==pf));
    Maillon*A=liste(n,s),*B=liste(n,s); int t2[40]; memcpy(t2,s,n*4);memcpy(t2+n,s,n*4);Tri_insertion1(2*n,t2); A=Fusion(A,B); assert(egale(A,2*n,t2)); libere(A);
    int W=rand()%15,w[12],g[12]; for(int i=0;i<n;i++){w[i]=1+rand()%6;g[i]=rand()%9;} int best=0; for(int m=0;m<1<<n;m++){int p=0,h=0;for(int i=0;i<n;i++)if(m>>i&1){p+=w[i];h+=g[i];} if(p<=W&&h>best)best=h;} assert(best==SacADos(n,w,g,W));
  }
  assert(BienParenthese("{[()]()}")&&!BienParenthese("([)]")&&!BienParenthese("(")&&!BienParenthese(")"));
  FileC f={0}; int x; for(int k=0;k<30;k++){ assert(Enfiler(&f,k)&&Enfiler(&f,-k)); assert(Defiler(&f,&x)&&x==k&&Defiler(&f,&x)&&x==-k);} for(int i=0;i<8;i++)assert(Enfiler(&f,i)); assert(!Enfiler(&f,1));
  Noeud*a=NULL; int o[]={50,30,70,20,40,60,80}; for(int i=0;i<7;i++)a=Inserer(a,o[i]); assert(Taille(a)==7&&Hauteur(a)==3&&Feuilles(a)==4&&EstABR(a,LONG_MIN,LONG_MAX)); a->g->d->val=55; assert(!EstABR(a,LONG_MIN,LONG_MAX));
  int G[6][6]={0}; int E[][2]={{0,1},{0,2},{1,3},{2,3},{3,4}}; for(int i=0;i<5;i++)G[E[i][0]][E[i][1]]=G[E[i][1]][E[i][0]]=1; int D[6]; Largeur(6,G,0,D); int at[]={0,1,1,2,3,-1}; assert(!memcmp(D,at,sizeof D));
  for(int n=0;n<20;n++) assert(Fib(n)==FibDyn(n)); assert(Reines(0,4)==2&&Reines(0,6)==4&&Reines(0,8)==92); bool P[101]; Crible(100,P); int k=0; for(int i=0;i<=100;i++)k+=P[i]; assert(k==25); assert(Puiss(3,13)==1594323);
  int w[]={2,3,4,5},g[]={3,4,5,8}; printf("sac=%d\n",SacADos(4,w,g,8));
}
