/* v238: Benincasa-Dowker smeared 4D causal-set d'Alembertian on Poisson sprinklings of a past light cone (see stlight_predeclared.md)
   usage: stlight T nsprinkle seed eps  -> prints per-sprinkling responses for each test wave */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=rotl(a,55)^b^(b<<14);s[1]=rotl(b,36);return r;}
static inline double ur(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static long poisson(double lam){ double g=lam+sqrt(lam)*sqrt(-2*log(ur()))*cos(2*M_PI*ur()); return (long)floor(g+0.5);} /* lam ~1e4: normal approx */
typedef struct{double t,x,y,z;}P;
static int cmp(const void*a,const void*b){double d=((P*)a)->t-((P*)b)->t;return (d>0)-(d<0);}
int main(int argc,char**argv){
  double T=atof(argv[1]); int ns=atoi(argv[2]); s[0]=0x9E3779B97F4A7C15ULL^atol(argv[3]); s[1]=0xBF58476D1CE4E5B9ULL; for(int i=0;i<20;i++)nxt();
  const double eps=atof(argv[4]), m=0.2, pref=4/sqrt(6)*sqrt(eps);
  const int NW=8; /* t2, x2, rest, null, eta1, eta2, eta3 (complex), plus count */
  double E[4],Pp[4]; for(int k=0;k<4;k++){E[k]=m*cosh(k);Pp[k]=m*sinh(k);}  /* k=0 rest */
  double V=M_PI*pow(T,4)/3;
  P*p=malloc(sizeof(P)*(size_t)(V*1.5+1000)); int*n=malloc(sizeof(int)*(size_t)(V*1.5+1000));
  for(int sp=0;sp<ns;sp++){
    long M=poisson(V);
    for(long i=0;i<M;i++){double t=-T*pow(ur(),0.25); double r=-t*cbrt(ur());
      double cz=2*ur()-1, ph=2*M_PI*ur(), sz=sqrt(1-cz*cz);
      p[i].t=t; p[i].x=r*sz*cos(ph); p[i].y=r*sz*sin(ph); p[i].z=r*cz;}
    qsort(p,M,sizeof(P),cmp);              /* increasing t (most negative first) */
    for(long i=0;i<M;i++){int c=0; double ti=p[i].t,xi=p[i].x,yi=p[i].y,zi=p[i].z;
      for(long j=i+1;j<M;j++){double dt=p[j].t-ti; double dx=p[j].x-xi,dy=p[j].y-yi,dz=p[j].z-zi;
        if(dx*dx+dy*dy+dz*dz<dt*dt)c++;}
      n[i]=c;}
    double st2=0,sx2=0,re[5]={0},im[5]={0};
    for(long i=0;i<M;i++){double nn=n[i], e=eps;
      double f=exp(nn*log1p(-e))*(1-9*e*nn/(1-e)+8*e*e*nn*(nn-1)/((1-e)*(1-e))-(4.0/3)*e*e*e*nn*(nn-1)*(nn-2)/((1-e)*(1-e)*(1-e)));
      double t=p[i].t,x=p[i].x; st2+=f*t*t; sx2+=f*x*x;
      double ph[5]={m*t, m*(t-x), E[1]*t-Pp[1]*x, E[2]*t-Pp[2]*x, E[3]*t-Pp[3]*x};
      for(int k=0;k<5;k++){re[k]+=f*cos(ph[k]); im[k]-=f*sin(ph[k]);}}
    /* phi(x)=value at origin: t2=x2=0, waves=1 */
    printf("%ld %.10e %.10e",M,pref*eps*st2,pref*eps*sx2);
    for(int k=0;k<5;k++)printf(" %.10e %.10e",pref*(-1+eps*re[k]),pref*eps*im[k]);
    printf("\n"); fflush(stdout);}
  return 0;}
