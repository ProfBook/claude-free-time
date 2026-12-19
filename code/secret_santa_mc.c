/* Independent fast Monte Carlo of the hat Secret Santa weight (notes/19).
 * Same process as tv_chain in secret_santa_limit.py, different code, RNG and random-number use.
 * At name i (i = n..1), i drawers are free, F of them behind i. x = U*i: floor(x) picks the
 * drawer (floor(x) < F: exceedance J, weight 1+1/k), and frac(x), independent of it, decides
 * whether drawer i itself is free, prob (i-F)/i. floor(x) == F and drawer i free: fixed point.
 * build: gcc -O3 -march=native secret_santa_mc.c -lm
 * usage: prog n walks seed > survivors.f64   (writes X = sum_k J_k ln(1+1/k), no constant) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#define L 8
typedef int64_t I __attribute__((vector_size(8*L)));
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);
  z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
typedef double V __attribute__((vector_size(8*L)));
typedef uint64_t U __attribute__((vector_size(8*L)));
#define IF(m) ((V)((U)(m)&(U)one))                       /* comparison mask -> 1.0 / 0.0 */
int main(int c,char**v){
  if(c<4)return 1;
  long n=atol(v[1]),walks=atol(v[2]);uint64_t seed=strtoull(v[3],0,10);
  double*w=malloc(n*sizeof*w);w[0]=0;for(long k=1;k<n;k++)w[k]=log1p(1.0/k);
  U s0,s1,s2,s3;                                          /* xoshiro256+ per lane */
  for(int j=0;j<L;j++){s0[j]=sm(&seed);s1[j]=sm(&seed);s2[j]=sm(&seed);s3[j]=sm(&seed);}
  const V zero={0},one=zero+1.0;
  for(long b=0;b<walks;b+=L){
    V F=zero,X=zero,dead=zero;
    for(long k=0;k<n;k++){
      double i=n-k;
      U r=s0+s3,t=s1<<17;
      s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=(s3<<45)|(s3>>19);
      V x=((V)((r>>12)|0x3ff0000000000000ULL)-1.0)*i,fl;
      fl=__builtin_convertvector(__builtin_convertvector(x,I),V);      /* floor, x >= 0 */
      V J=IF(fl<F),d=IF((x-fl)*i<i-F);
      dead+=IF(fl==F)*d;X+=J*w[k];F+=d-J;
    }
    for(int j=0;j<L;j++)if(dead[j]==0){double y=X[j];fwrite(&y,8,1,stdout);}
  }
  return 0;
}
