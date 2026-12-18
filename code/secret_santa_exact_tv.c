/* Generating function of the hat Secret Santa weight, evaluated at many complex points.
 *
 * Scan indices from the end (k = n-i = 0..n-1). State u = number of drawers > i whose
 * giver is still undecided (= number of names > i still unplaced). With r = n-k indices
 * left, a uniform permutation is the chain
 *     u -> u-1 : u^2/r^2            (one exceedance, weight z_k)
 *     u -> u   : 2u(r-u)/r^2        (half of it an exceedance: weight z_k + 1)
 *     u -> u+1 : (r-u)(r-u-1)/r^2   (the missing (r-u)/r^2 is a fixed point: killed)
 * so the mass reaching u=0, r=0 is F(z) = E_perm[ 1{derangement} prod_k z_k^{J_k} ].
 * Here z_k = (1+1/k)^{a + i t}. States further than W sd from the mean are dropped.
 *
 * usage: prog n W a t1 t2 ...   prints Re F, Im F per t
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define B 8
typedef double v8[B];
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage: n W a t...\n");return 1;}
  long n=atol(argv[1]); double W=atof(argv[2]),a=atof(argv[3]); int T=argc-4;
  v8*R=aligned_alloc(64,sizeof(v8)*(n/2+64)),*I=aligned_alloc(64,sizeof(v8)*(n/2+64));
  if(!R||!I) return 2;
  for(int b=0;b<T;b+=B){
    double t[B]; for(int j=0;j<B;j++) t[j]=atof(argv[4+(b+j<T?b+j:T-1)]);
    for(long u=0;u<n/2+64;u++)for(int j=0;j<B;j++)R[u][j]=I[u][j]=0;
    for(int j=0;j<B;j++)R[1][j]=1;        /* R[u+1] holds state u */
    long lo=0,hi=0;                       /* occupied states */
    for(long k=0;k<n;k++){
      double r=n-k,ir2=1/(r*r); double zr[B],zi[B];
      double c=k?log1p(1.0/k):0;
      for(int j=0;j<B;j++){double m=exp(a*c);zr[j]=m*cos(t[j]*c);zi[j]=m*sin(t[j]*c);}
      double m1=k+1, mu=m1*(n-m1)/n, sd=mu/sqrt((double)n)+1;
      long nlo=(long)floor(mu-W*sd), nhi=(long)ceil(mu+W*sd);
      if(nlo<lo-1)nlo=lo-1; if(nlo<0)nlo=0;
      if(nhi>hi+1)nhi=hi+1; if(nhi>n-k-1)nhi=n-k-1;
      /* ascending sweep in place, keeping old[v-1] */
      double pr[B],pi[B]; long s=nlo; 
      for(int j=0;j<B;j++){ int ok=(s-1>=lo); pr[j]=ok?R[s][j]:0; pi[j]=ok?I[s][j]:0; }
      for(long v=s;v<=nhi;v++){
        double up=(v+1.0)*(v+1.0)*ir2, st=v*(r-v)*ir2, dn=(r-v+1)*(r-v)*ir2;
        for(int j=0;j<B;j++){
          double or_=R[v+1][j],oi=I[v+1][j],hr=R[v+2][j],hi_=I[v+2][j];
          double xr=up*hr+st*or_, xi=up*hi_+st*oi;
          R[v+1][j]=zr[j]*xr-zi[j]*xi+st*or_+dn*pr[j];
          I[v+1][j]=zr[j]*xi+zi[j]*xr+st*oi+dn*pi[j];
          pr[j]=or_;pi[j]=oi;
        }
      }
      for(long v=lo;v<nlo;v++)for(int j=0;j<B;j++)R[v+1][j]=I[v+1][j]=0;
      for(long v=nhi+1;v<=hi+1;v++)for(int j=0;j<B;j++)R[v+1][j]=I[v+1][j]=0;
      lo=nlo;hi=nhi;
    }
    for(int j=0;j<B&&b+j<T;j++)printf("%.17g %.17g\n",R[1][j],I[1][j]);
  }
  return 0;
}
