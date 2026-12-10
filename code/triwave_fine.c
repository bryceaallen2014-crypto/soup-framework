/* v243: wave response of the averaged triangle action (see triwave_predeclared.md).
   usage: triwave omega delta  -> prints I_k (k=0..3), the monomial-weight integrals e^{-xi} xi^k, divided by omega^2 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
static void gl(int n,double*x,double*w){ for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),z1,pp;
  do{double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2*j+1)*z*p2-j*p3)/(j+1);} pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);
  x[i]=-z;w[i]=2/((1-z*z)*pp*pp);}}
static double T2(double p1,double p2){ /* |T|^2 */
  if(fabs(p1)<1e-6&&fabs(p2)<1e-6) return 1.0;
  double complex e1=cexp(-I*p1)-1, e2=cexp(-I*p2)-1, num=p2*e1-p1*e2; double den=p1*p2*(p1-p2);
  if(fabs(den)<1e-14*(1+fabs(p1*p2*p2))){ /* near-degenerate: tiny shift */ p1+=1e-7; e1=cexp(-I*p1)-1; num=p2*e1-p1*e2; den=p1*p2*(p1-p2);}
  double complex t=2*num/den; return creal(t*conj(t));}
int main(int argc,char**argv){
  double om=atof(argv[1]), de=atof(argv[2]), eps=0.1;
  int nt=36,ns=24,nr=20,nc=16; double xt[64],wt[64],xs[64],ws[64],xr[64],wr[64],xc[64],wc[64];
  gl(nt,xt,wt);gl(ns,xs,ws);gl(nr,xr,wr);gl(nc,xc,wc);
  double tmax=pow(24*45/(M_PI*eps),0.25); double Iv[4]={0,0,0,0};
  for(int it=0;it<nt;it++){double tau=(xt[it]+1)/2*tmax, wtau=wt[it]*tmax/2;
    double xi=eps*M_PI*pow(tau,4)/24, base=exp(-xi);
    double amax=acosh(1+40/(de*tau)); /* damping e^{-de tau cosh a} < e^-40 beyond */
    /* boost grid: step limited by phase w*tau*sinh(a) changes and by 0.02 */
    double a=0, acc=0;
    while(a<amax){
      double ph=om*tau*cosh(a)+1e-9; double da=fmin(0.01,0.15/(om*tau*sinh(a)+1e-12)); if(a+da>amax)da=amax-a;
      double am=a+da/2, ch=cosh(am), sh=sinh(am);
      double damp=exp(-de*tau*ch), meas=4*M_PI*sh*sh;
      double inner=0;
      for(int half=0;half<2;half++) for(int is=0;is<ns;is++){double s=(xs[is]+1)/4*tau+half*tau/2, wS=ws[is]*tau/4, rmax=fmin(s,tau-s);
        for(int ir=0;ir<nr;ir++){double rho=(xr[ir]+1)/2*rmax, wR=wr[ir]*rmax/2;
          for(int ic=0;ic<nc;ic++){double c=xc[ic], sn2=1-c*c;
            double u0=ch*s+sh*rho*c;
            double f2=tau*tau*rho*rho*(c*c+ch*ch*sn2)/3;          /* rotation-averaged |u0 P - P0 u|^2 (unit E) */
            inner+=wS*wR*wc[ic]*2*M_PI*rho*rho*f2/8*T2(om*u0,om*tau*ch);}}}
      acc+=da*meas*damp*inner; a+=da; (void)ph;}
    double tot=wtau*pow(tau,3)*acc;
    for(int k=0;k<4;k++) Iv[k]+=tot*base*pow(xi,k);}
  /* field amplitude: |E| = omega for A of unit size; inner used unit E already, so I_k is per unit E^2 */
  printf("%.15e %.15e %.15e %.15e\n",Iv[0],Iv[1],Iv[2],Iv[3]); return 0;}
