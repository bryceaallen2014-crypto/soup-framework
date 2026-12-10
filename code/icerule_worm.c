/* v236: worm Monte Carlo for three-state ice flows on a random grain graph (see icerule_predeclared.md).
   usage: icerule_worm graph.bin steps seed out_prefix */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=rotl(a,55)^b^(b<<14);s[1]=rotl(b,36);return r;}
static inline double urand(void){return (nxt()>>11)*(1.0/9007199254740992.0);}
#define NK 9
#define NB 60
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); int N,E; fread(&N,4,1,f); fread(&E,4,1,f);
  int*eu=malloc(8*E); fread(eu,4,2*E,f);
  double*d=malloc(24*E),*mid=malloc(24*E); fread(d,8,3*E,f); fread(mid,8,3*E,f); double*pos=malloc(24*N); if(fread(pos,8,3*N,f)!=(size_t)(3*N))return 1; fclose(f);
  long steps=atol(argv[2]); s[0]=0x9E3779B97F4A7C15ULL^atol(argv[3]); s[1]=0xD1B54A32D192ED03ULL; for(int i=0;i<20;i++)nxt();
  int*deg=calloc(N,4); for(int e=0;e<E;e++){deg[eu[2*e]]++;deg[eu[2*e+1]]++;}
  int*off=malloc(4*(N+1)); off[0]=0; for(int v=0;v<N;v++)off[v+1]=off[v]+deg[v];
  int*adj=malloc(8*off[N]); int*fill=calloc(N,4);
  for(int e=0;e<E;e++){int u=eu[2*e],v=eu[2*e+1];
    adj[2*(off[u]+fill[u])]=e; adj[2*(off[u]+fill[u])+1]=+1; fill[u]++;
    adj[2*(off[v]+fill[v])]=e; adj[2*(off[v]+fill[v])+1]=-1; fill[v]++;}
  int kv[NK][3]={{1,0,0},{0,1,0},{0,0,1},{1,1,0},{1,-1,0},{1,0,1},{1,0,-1},{0,1,1},{0,1,-1}};
  double*ph=malloc(sizeof(double)*2*NK*E);
  for(int e=0;e<E;e++)for(int k=0;k<NK;k++){double a=2*M_PI*(kv[k][0]*mid[3*e]+kv[k][1]*mid[3*e+1]+kv[k][2]*mid[3*e+2]);
    ph[2*(e*NK+k)]=cos(a); ph[2*(e*NK+k)+1]=sin(a);}
  double B[NK][3][2]={{{0}}};
  signed char*fl=calloc(E,1);
  double hist[NB]={0}; double closed=0; double Lacc[NK]={0},Tacc[NK]={0}; long nmeas=0; long acc=0;
  int t=nxt()%N,h=t; long burn=steps/10;
  for(long it=0;it<steps;it++){
    int dv=deg[h]; int j=off[h]+nxt()%dv; int e=adj[2*j], sg=adj[2*j+1];
    int nf=fl[e]+sg;
    if(nf>=-1&&nf<=1){int w=(sg>0)?eu[2*e+1]:eu[2*e];
      if(deg[w]<=dv || urand()<(double)dv/deg[w]){fl[e]=nf;h=w;acc++;
        for(int k=0;k<NK;k++){double c=ph[2*(e*NK+k)],sn=ph[2*(e*NK+k)+1];
          for(int a=0;a<3;a++){B[k][a][0]+=sg*d[3*e+a]*c;B[k][a][1]+=sg*d[3*e+a]*sn;}}}}
    if(it<burn)continue;
    if(h==t){closed+=1;
      if((nmeas&0)==0){ /* measure field on every closure */
        for(int k=0;k<NK;k++){double kn=sqrt(kv[k][0]*kv[k][0]+kv[k][1]*kv[k][1]+kv[k][2]*kv[k][2]);
          double lr=0,li=0,tot=0;for(int a=0;a<3;a++){lr+=kv[k][a]/kn*B[k][a][0];li+=kv[k][a]/kn*B[k][a][1];tot+=B[k][a][0]*B[k][a][0]+B[k][a][1]*B[k][a][1];}
          double L=lr*lr+li*li; Lacc[k]+=L; Tacc[k]+=tot-L;}
        nmeas++;}
      t=nxt()%N; h=t;   /* closed: choose a new tail */
    } else {double r2=0;for(int a=0;a<3;a++){double x=pos[3*h+a]-pos[3*t+a];x-=round(x);r2+=x*x;}
      int b=(int)(sqrt(r2)/(0.6/NB)); if(b<NB)hist[b]+=1;}
  }
  char fn[256]; sprintf(fn,"%s.txt",argv[4]); FILE*o=fopen(fn,"w");
  fprintf(o,"steps %ld accepted %ld closed %.0f measurements %ld\n",steps,acc,closed,nmeas);
  for(int k=0;k<NK;k++)fprintf(o,"k %d %d %d L %.6e T %.6e\n",kv[k][0],kv[k][1],kv[k][2],Lacc[k]/nmeas,Tacc[k]/nmeas);
  for(int b=0;b<NB;b++)fprintf(o,"bin %d %.6e\n",b,hist[b]);
  fclose(o); return 0;}
