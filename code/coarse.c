/* v260: coarse-grained noise of the smeared Benincasa-Dowker operator (see coarse_predeclared.md)
   usage: coarse L T eps nsprinkle seed > out.txt
   output per base point: sprinkling t x y z  Re[B phi/phi]_rest  Re[B phi/phi]_boost2  cone_size */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=rotl(a,55)^b^(b<<14);s[1]=rotl(b,36);return r;}
static inline double ur(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static long poisson(double lam){ double g=lam+sqrt(lam)*sqrt(-2*log(ur()))*cos(2*M_PI*ur()); return (long)floor(g+0.5);}
typedef struct{double t,x,y,z;}P;
static int cmp(const void*a,const void*b){double d=((P*)a)->t-((P*)b)->t;return (d>0)-(d<0);}
int main(int argc,char**argv){
  double L=atof(argv[1]),T=atof(argv[2]),eps=atof(argv[3]); int ns=atoi(argv[4]);
  s[0]=0x9E3779B97F4A7C15ULL^atol(argv[5]); s[1]=0xBF58476D1CE4E5B9ULL; for(int i=0;i<20;i++)nxt();
  const double m=0.2, pref=4/sqrt(6)*sqrt(eps), E2=m*cosh(2.0), P2=m*sinh(2.0);
  const double S=L+2*T, Tt=T+L, V=Tt*S*S*S;
  size_t cap=(size_t)(V*1.2+1000);
  P*p=malloc(sizeof(P)*cap); P*c=malloc(sizeof(P)*200000); int*n=malloc(sizeof(int)*200000);
  double l1=log1p(-eps), q=eps/(1-eps);
  for(int sp=0;sp<ns;sp++){
    long M=poisson(V);
    for(long i=0;i<M;i++){p[i].t=-Tt*ur(); p[i].x=S*(ur()-0.5); p[i].y=S*(ur()-0.5); p[i].z=S*(ur()-0.5);}
    qsort(p,M,sizeof(P),cmp);
    long lo=0;
    for(long b=0;b<M;b++){
      P X=p[b]; if(X.t<-L||fabs(X.x)>L/2||fabs(X.y)>L/2||fabs(X.z)>L/2) continue;
      while(p[lo].t<X.t-T) lo++;
      int K=0;
      for(long j=lo;j<b;j++){double dt=X.t-p[j].t,dx=p[j].x-X.x,dy=p[j].y-X.y,dz=p[j].z-X.z;
        if(dt>0&&dx*dx+dy*dy+dz*dz<dt*dt) c[K++]=p[j];}
      /* c is in increasing t; n[i] = number of cone events in the future of c[i] */
      for(int i=0;i<K;i++){int cnt=0; double ti=c[i].t,xi=c[i].x,yi=c[i].y,zi=c[i].z;
        for(int j=i+1;j<K;j++){double dt=c[j].t-ti,dx=c[j].x-xi,dy=c[j].y-yi,dz=c[j].z-zi;
          if(dx*dx+dy*dy+dz*dz<dt*dt)cnt++;}
        n[i]=cnt;}
      double r0=0,r2=0;
      for(int i=0;i<K;i++){double nn=n[i];
        double f=exp(nn*l1)*(1-9*q*nn+8*q*q*nn*(nn-1)-(4.0/3)*q*q*q*nn*(nn-1)*(nn-2));
        double dt=c[i].t-X.t, dx=c[i].x-X.x;
        r0+=f*cos(m*dt); r2+=f*cos(E2*dt-P2*dx);}
      printf("%d %.6f %.6f %.6f %.6f %.10e %.10e %d\n",sp,X.t,X.x,X.y,X.z,pref*(-1+eps*r0),pref*(-1+eps*r2),K);
    }
    fflush(stdout);
  }
  return 0;}
