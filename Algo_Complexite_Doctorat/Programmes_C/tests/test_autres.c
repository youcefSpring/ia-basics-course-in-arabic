#include "outils.h"
#include "../tri_fusion_int.c"
#include "../abr_inserer.c"
#include "../abr_infixe.c"
#include "../colonnes.c"
#include "../fixbst1.c"
#include "../fixbst2.c"
#include "../sommes_n.c"
#include "../prodpaire1.c"
#include "../prodpaire2.c"
#include "../incrementer.c"
#include "../deux_max.c"
#include "../tri_nain.c"
#include "../grand_premier.c"
#include "../frequence.c"
#include "../degre.c"
#include "../dominant.c"
#include "../puissance2n.c"
#include "../cactus.c"
#include "../postfixe.c"
#include "../concat_abr.c"
#include "../affiche_abr.c"
#include "../tas_insert0.c"
#include "../infixe_iter.c"
#define PointFixe PF1
#include "../bejaia1.c"
#undef PointFixe
#include "../mediane.c"
#include "../catalan.c"
#include "../pluie.c"
#include "../bulles_liste.c"
#include "../tri_505.c"
static int appels; 
static char B0[4000]; static FILE*S0; static void cap(void){ S0=stdout; memset(B0,0,sizeof B0); stdout=fmemopen(B0,sizeof B0,"w"); } static void fincap(void){ fclose(stdout); stdout=S0; }
static long nbmod; static int f(int n){ if(n==1)return 1; if(n==2)return 2; for(int k=f(n-1);k>1;k=f(k-1)){ nbmod++; if(n%k==0) return f(n-1);} return n; }
int main(void){ (void)appels;
  for(int e=0;e<3000;e++){ int n=2+rand()%10,a[20],s[20]; for(int i=0;i<n;i++) a[i]=s[i]=rand()%21-10; TriFusionInt(n,s);
    int u,v,x,y,t[20]; ProduitMax1(n,a,&u,&v); memcpy(t,a,n*4); ProduitMax2(n,t,&x,&y); assert(u*v==x*y); DeuxMax(n,a,&u,&v); assert(u==s[n-1]&&v==s[n-2]); memcpy(t,a,n*4); TriNain(n,t); assert(!memcmp(t,s,n*4));
    int h[21],N=0; for(int i=0;i<n;i++){ INSERT(h,&N,a[i]); for(int k=1;k<N;k++) assert(h[(k-1)/2]>=h[k]); }
    Maillon*l=liste(n,a); TriBullesListe(l); assert(egale(l,n,s)); libere(l); int z[20],zs[20]; for(int i=0;i<n;i++) z[i]=zs[i]=5*(rand()%3)-5; TriFusionInt(n,zs); l=liste(n,z); Tri505(l); assert(egale(l,n,zs)); libere(l);
    int w[20]; for(int i=0;i<n;i++) w[i]=rand()%6; long eau=0; for(int i=0;i<n;i++){ int g=0,d=0; for(int k=0;k<=i;k++) if(w[k]>g)g=w[k]; for(int k=i;k<n;k++) if(w[k]>d)d=w[k]; eau+=(g<d?g:d)-w[i]; } assert(Eau(n,w)==eau);
    int B[20],C2[20],U[40]; for(int i=0;i<n;i++){B[i]=rand()%30;C2[i]=rand()%30;} TriFusionInt(n,B); TriFusionInt(n,C2); memcpy(U,B,n*4); memcpy(U+n,C2,n*4); TriFusionInt(2*n,U); assert(Mediane(B,C2,n)==U[n-1]);
    Noeud*r=NULL; for(int i=0;i<n;i++) r=Inserer(r,rand()%50); int T[20],m=0; Infixe(r,T,&m); 
    char att[400]="",*p=att; for(int i=0;i<m;i++) p+=sprintf(p,"%d ",T[i]); cap(); Croissant(r); fincap(); assert(!strcmp(att,B0)); cap(); InfixeIteratif(r); fincap(); assert(!strcmp(att,B0));
    p=att; for(int i=m-1;i>=0;i--) p+=sprintf(p,"%d ",T[i]); cap(); Decroissant(r); fincap(); assert(!strcmp(att,B0));
    if(m>=2){ int i=rand()%m,j=rand()%m; int T2[20],k; memcpy(T2,T,m*4); int q=T2[i];T2[i]=T2[j];T2[j]=q; k=0; Remettre(r,T2,&k); FixBetterBST(r); k=0; int T3[20]; Infixe(r,T3,&k); assert(!memcmp(T3,T,m*4)); k=0; Remettre(r,T2,&k); FixBST(r,T3); k=0; Infixe(r,T3,&k); assert(!memcmp(T3,T,m*4)); }
    Noeud*A=NULL,*Bb=NULL; for(int i=0;i<n;i++){A=Inserer(A,rand()%50);Bb=Inserer(Bb,60+rand()%50);} Noeud*Z=e%2?AsousB(A,Bb):BsousA(A,Bb); int k=0,TT[40]; Infixe(Z,TT,&k); for(int i=1;i<k;i++) assert(TT[i-1]<TT[i]); libere_a(Z); libere_a(r);
    int G[n][n]; for(int i=0;i<n;i++)for(int j=0;j<=i;j++) G[i][j]=G[j][i]=i!=j&&rand()%3==0; for(int i=0;i<n;i++) assert(degre(n,G,i)==degreRec(n,G,i,n)); int D[20],md=1+rand()%n; for(int i=0;i<md;i++)D[i]=rand()%n; bool dom=true; for(int i=0;i<n;i++){bool o=false; for(int q=0;q<md;q++) o|=D[q]==i||G[i][D[q]]; dom&=o;} assert(dom==IsDominantSet(n,G,md,D));
    int bits[8],nv=0; int nb=1+rand()%7; for(int i=0;i<nb;i++){bits[i]=rand()%2;nv=2*nv+bits[i];} cap(); Incrementer(bits,nb-1); fincap(); int r2=(nv+1)%(1<<nb); assert((int)strlen(B0)==nb&&strtol(B0,0,2)==r2);
    int F1[26],F2[26]; char tx[30]; for(int i=0;i<30;i++) tx[i]='A'+rand()%26; Frequence26(30,tx,F1); Frequence1(30,tx,F2); assert(!memcmp(F1,F2,sizeof F1));
  }
  for(int n=1;n<40;n++){ assert(SommeA(n)==SommeC(n)&&SommeB(n)==SommeC(n)); }
  for(int n=1;n<=26;n++){ nbmod=0; int r=f(n); assert(r==PlusGrandPremier(n)); printf("T(%d)=%ld ",n,nbmod);} puts("");
  int M[3][4]={{1,9,3,0},{1,9,3,0},{1,9,3,1}}; PermuterColonnes(3,4,M); assert(M[0][1]==0&&M[0][3]==9&&M[2][1]==1);
  char r[50]; VersPostfixe("A+B*C^D/E-F",r); assert(!strcmp(r,"ABCD^*E/+F-")); VersPostfixe("A-B-C",r); assert(!strcmp(r,"AB-C-")); VersPostfixe("A^B^C",r); assert(!strcmp(r,"ABC^^"));
  assert(Puissance(2,5)==4294967296.0); int p1[]={3,0,2,0,4},p2[]={0,1,0,2,1,0,1,3,2,1,2,1}; assert(Eau(5,p1)==7&&Eau(12,p2)==6);
  assert(C(2)==2&&C(3)==5&&C(4)==14); int A[]={0,5,4,3,9}; assert(PF1(4,A)&&Somme(4,A)==21&&SommeDPR(A,1,4)==21);
  int T[]={15,25,36,1,1,25,63,8,8,8,1,1,1,8,9,8,96,8},i=0,j=0,m=0,c=0,it=0,L=18; while(i<L){it++; if(T[i]==T[j])c++; j++; if(j>=L){if(c>m)m=c;c=0;i++;j=i;}} printf("Fun=%d tours=%d\n",m,it);
  pile_node b[10]; for(int k=1;k<=9;k++) b[k].bloc=k; empiler(b+1);empiler(b+2);empiler(b+3);empiler(b+4);depiler();depiler();empiler(b+5);empiler(b+6);empiler(b+7);depiler();depiler();empiler(b+8);empiler(b+9); assert(b[9].pere==b+8&&b[8].pere==b+5&&b[6].pere==b+5&&b[3].pere==b+2&&b[5].pere==b+2);
}
