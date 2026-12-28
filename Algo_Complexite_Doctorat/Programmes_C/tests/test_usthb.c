#include "outils.h"
#include "../tri_insertion.c"
#include "../tri_insertion2.c"
#include "../tri_insertion3.c"
#include "../no2slash1.c"
#include "../no2slash2.c"
#include "../prod_naif.c"
#include "../prod_dpr.c"
#include "../prod_lineaire.c"
#include "../abr_inserer.c"
#include "../abr_supprimer.c"
#include "../abr_infixe.c"
#include "../inv_naif.c"
#include "../inv_dpr.c"
#include "../inv_fusion.c"
#include "../somme_paire.c"
#include "../fusion_abr.c"
#include "../tri_fusion_int.c"
#include "../ecart_max.c"
#include "../ecart_min.c"
#include "../equilibre1.c"
#include "../equilibre2.c"
#include "../creuse_somme.c"
#include "../sous_somme_verif.c"
#include "../sous_somme.c"
#include "../ensemble_bool.c"
#include "../tas.c"
#include "../tas_tri.c"
#include "../tas_chercher.c"
#include "../tas_inserer.c"
#include "../sat.c"
static void aff(const char*s,const int*A,int n){ printf("%s:",s); for(int i=0;i<n;i++) printf(" %d",A[i]); puts(""); }
static bool abr(Noeud*a,int lo,int hi){ return !a||(a->val>lo&&a->val<hi&&abr(a->g,lo,a->val)&&abr(a->d,a->val,hi)); }
int main(void){
  for(int e=0;e<3000;e++){ int n=2+rand()%12,a[20],b[20],c[20],d[20],r[20]; for(int i=0;i<n;i++) a[i]=b[i]=c[i]=d[i]=r[i]=rand()%15;
    Tri_insertion1(n,a); Tri_insertion2(n,b); Tri_insertion3(c,n); TriFusionInt(n,d); assert(trie(n,a)&&!memcmp(a,b,n*4)&&!memcmp(a,c,n*4)&&!memcmp(a,d,n*4));
    int h[21]; memcpy(h+1,r,n*4); ConstruireTas(h,n); for(int i=2;i<=n;i++) assert(h[i/2]>=h[i]); for(int x=0;x<15;x++){ int p=Chercher(h,n,1,x),in=0; for(int i=0;i<n;i++) in|=r[i]==x; assert(!!p==in&&(!p||h[p]==x)); }
    int m=n-1; int h2[21]; memcpy(h2+1,h+1,m*4); InsererTas(h2,&m,7); assert(m==n); for(int i=2;i<=m;i++) assert(h2[i/2]>=h2[i]); TriTas(h,n); assert(!memcmp(h+1,a,n*4));
    int aux[20],t[20]; memcpy(t,r,n*4); long k=NbInversion1(n,r); assert(k==NbInversion2(r,0,n-1)); assert(k==NbInversion3(t,aux,0,n-1)); assert(trie(n,t));
    double q[20]; for(int i=0;i<n;i++) q[i]=(rand()%9)/2.0; Res x=ProduitNaif(n,q),y=ProduitDPR(q,0,n-1),z=ProduitLineaire(n,q); assert(x.p==y.p&&x.p==z.p); double pr=1; for(int i=z.i;i<=z.j;i++) pr*=q[i]; assert(pr==z.p); pr=1; for(int i=y.i;i<=y.j;i++) pr*=q[i]; assert(pr==y.p);
    double sd[20]; for(int i=0;i<n;i++) sd[i]=a[i]; double X=rand()%30; int g,dd; bool ok=false; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) ok|=a[i]+a[j]==X; assert(SommePaire(n,sd,X,&g,&dd)==ok);
    int u,v,mx=0,mn=99; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int w=abs(r[i]-r[j]); if(w>mx)mx=w; if(w<mn)mn=w;} EcartMax(n,r,&u,&v); assert(v-u==mx); memcpy(t,r,n*4); EcartMin(n,t,&u,&v); assert(v-u==mn);
    int ab[20]; for(int i=0;i<n;i++) ab[i]=rand()%2?1:-1; int L=0; for(int i=0;i<n;i++)for(int j=i;j<n;j++) if(Equilibree(ab,i,j)&&j-i+1>L)L=j-i+1; assert(L==LongMax(n,ab)&&L==LongMaxLineaire(n,ab));
    Triplet A[40],B[40],C[80]; int ka=0,kb=0,MA[5][5],MB[5][5]; for(int i=0;i<5;i++)for(int j=0;j<5;j++){ MA[i][j]=rand()%3?0:rand()%5-2; MB[i][j]=rand()%3?0:rand()%5-2; if(MA[i][j])A[ka++]=(Triplet){MA[i][j],i,j}; if(MB[i][j])B[kb++]=(Triplet){MB[i][j],i,j}; } int kc=SommeCreuse(A,ka,B,kb,C),q0=0; for(int i=0;i<5;i++)for(int j=0;j<5;j++) if(MA[i][j]+MB[i][j]){ assert(C[q0].v==MA[i][j]+MB[i][j]&&C[q0].l==i&&C[q0].c==j); q0++; } assert(q0==kc);
    long T=rand()%60; bool ch[20],ex=false; for(int s=0;s<1<<n;s++){ long so=0; for(int i=0;i<n;i++) if(s>>i&1) so+=r[i]+1; ex|=so==T; } int E[20]; for(int i=0;i<n;i++)E[i]=r[i]+1; bool f=SousSomme(n,E,0,T,ch); assert(f==ex); if(f) assert(Verifier(n,E,ch,T));
    Noeud*ar=NULL; for(int i=0;i<n;i++) ar=Inserer(ar,r[i]); assert(abr(ar,-1,99)); ar=Supprimer(ar,r[0]); assert(abr(ar,-1,99)); int in[20],ni=0; Infixe(ar,in,&ni); for(int i=0;i<ni;i++) assert(in[i]!=r[0]); Noeud*w=Construire(in,0,ni-1); int i2[20],n2=0; Infixe(w,i2,&n2); assert(ni==n2&&!memcmp(in,i2,ni*4)); libere_a(w); libere_a(ar);
    char s1[20],s2[20]; for(int i=0;i<n;i++) s1[i]=s2[i]=rand()%2?'/':'a'; int l1=no2slash1(s1,n),l2=no2slash2(s2,n); assert(l1==l2&&!memcmp(s1,s2,l1));
  }
  int inv[]={3,5,2,8,6,4,1,7},aux[20]; assert(NbInversion1(8,inv)==13); assert(NbInversion3(inv,aux,0,7)==13);
  int E[]={1,16,64,256,1040,1041,1093,1284,1344}; bool ch[9]; assert(SousSomme(9,E,0,3754,ch)); for(int i=0;i<9;i++) printf("%d ",ch[i]?E[i]:0); puts("");
  int A[13]={0,11,73,29,45,6,31,52,89,93,9}; for(int i=5;i>=1;i--){ Entasser(A,10,i); printf("i=%d",i); aff("",A+1,10);} int n=10; InsererTas(A,&n,90); aff("ins 90",A+1,n);
  bool S[21]={0}; int el[]={1,7,11,14,17}; for(int i=0;i<5;i++) S[el[i]]=true; assert(Successeur(S,20,7)==11&&Predecesseur(S,14)==11&&!Successeur(S,20,17)&&Recherche(S,7));
  int C[N][M]={{1,-1,0},{0,1,1},{-1,0,-1}}; bool e1[]={1,1,0},e2[]={1,0,0}; assert(validation_s(3,3,C,e1)&&!validation_s(3,3,C,e2));
  double T3[3]={0,0,0}; long R[30]={1,0,0}; for(int i=3;i<20;i++){ R[i]=5*R[i-1]-8*R[i-2]+4*R[i-3]; assert(R[i]==(i-3)*(1L<<i)+4);} assert(R[0]==1);(void)T3;
  int ord[]={61,37,77,18,53,72,83,9,29,42,57,68}; Noeud*a=NULL; for(int i=0;i<12;i++) a=Inserer(a,ord[i]); a=Inserer(a,43); assert(a->g->d->g->d->val==43); a=Supprimer(a,19); a=Supprimer(a,18); assert(a->g->g->val==29&&a->g->g->g->val==9);
  int abs[]={-1,-1,1,-1,1,1,-1}; assert(LongMaxLineaire(7,abs)==6);
}
