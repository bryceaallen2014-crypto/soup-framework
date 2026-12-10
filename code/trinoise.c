/* v242: sprinkled causal-triangle action with the integer-count weight g(n') (see tricount_predeclared.md)
   usage: trinoise T nsprinkle seed eps  -> per sprinkling: M S_E S_B */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=rotl(a,55)^b^(b<<14);s[1]=rotl(b,36);return r;}
static inline double ur(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static long poisson(double lam){double g=lam+sqrt(lam)*sqrt(-2*log(ur()))*cos(2*M_PI*ur());return (long)floor(g+0.5);}
typedef struct{double t,x,y,z;}P;
static int cmp(const void*a,const void*b){double d=((P*)a)->t-((P*)b)->t;return (d>0)-(d<0);}
int main(int argc,char**argv){
  double T=atof(argv[1]); int ns=atoi(argv[2]); s[0]=0x9E3779B97F4A7C15ULL^atol(argv[3]); s[1]=0x94D049BB133111EBULL; for(int i=0;i<20;i++)nxt();
  const double eps=atof(argv[4]), r=eps/(1-eps), c[4]={1,-1.8,0.7,-1.0/15};
  double V=M_PI*pow(T,4)/3; P*p=malloc(sizeof(P)*(size_t)(V*1.5+1000)); int*idx=malloc(sizeof(int)*(size_t)(V*1.5+1000));
  for(int sp=0;sp<ns;sp++){
    long M=poisson(V);
    for(long i=0;i<M;i++){double t=-T*pow(ur(),0.25),rr=-t*cbrt(ur()),cz=2*ur()-1,ph=2*M_PI*ur(),sz=sqrt(1-cz*cz);
      p[i].t=t;p[i].x=rr*sz*cos(ph);p[i].y=rr*sz*sin(ph);p[i].z=rr*cz;}
    qsort(p,M,sizeof(P),cmp);
    double SE=0,SB=0;
    for(long i=0;i<M;i++){ /* x = p[i]; collect y with x < y (all such y are < z = origin) */
      int m=0; for(long j=i+1;j<M;j++){double dt=p[j].t-p[i].t,dx=p[j].x-p[i].x,dy=p[j].y-p[i].y,dz=p[j].z-p[i].z;
        if(dx*dx+dy*dy+dz*dz<dt*dt)idx[m++]=j;}
      if(m==0)continue; double n=m-1;            /* n' excludes the middle event */
      if(n>600)continue;                           /* (0.9)^600 ~ 1e-28: negligible */
      double g=0,ff=1; for(int k=0;k<4;k++){ if(k>0)ff*=(n-(k-1)); g+=c[k]*pow(r,k)*ff; } g*=pow(1-eps,n);
      for(int q=0;q<m;q++){P*y=&p[idx[q]];
        double u0=y->t-p[i].t,u1=y->x-p[i].x,u2=y->y-p[i].y,u3=y->z-p[i].z;   /* u = y - x */
        double w0=-y->t,w1=-y->x,w2=-y->y,w3=-y->z;                             /* w = z - y, z = origin */
        double fE=0.5*(u0*w3-u3*w0), fB=0.5*(u1*w2-u2*w1);
        SE+=g*fE*fE/2; SB+=g*fB*fB/2;}}
    printf("%ld %.12e %.12e\n",M,SE,SB); fflush(stdout);}
  return 0;}
