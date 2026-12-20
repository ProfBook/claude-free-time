// Estimate how many ways the 1913 Wynne "Word-Cross" diamond can be filled from a word list.
//   wordcross_count LIST samples seed keep [exact]
// LIST: one lowercase word per line. keep: fraction of the list retained at random (1 = all).
// Method: sequential importance sampling. Slots are filled one at a time (most constrained
// first); a word is drawn with probability proportional to the product, over its still-open
// crossings, of the number of words the crossing slot would have left. Weight = 1/probability
// is an unbiased estimate of the number of fills. "exact" = count by plain backtracking,
// to test the estimator on small lists. Repeated words are allowed, as Wynne allowed DOVE twice.
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u; typedef vector<u> B;
int L[32]; vector<array<int,2>> slotc[32];          // slotc[s][i] = {crossing slot or -1, pos}
vector<string> W[8]; B M[8][7][26]; mt19937_64 rng;
static int cnt(const B&a,const B&b){int n=0;for(size_t i=0;i<a.size();i++)n+=__builtin_popcountll(a[i]&b[i]);return n;}
static int cnt(const B&a){int n=0;for(u x:a)n+=__builtin_popcountll(x);return n;}
void build(){ // 13x13 diamond |r-6|+|c-6|<=6 with the hole |r-6|+|c-6|<=2 removed
  auto in=[](int r,int c){if(r<0||c<0||r>12||c>12)return false;int d=abs(r-6)+abs(c-6);return d<=6&&d>2;};
  map<pair<int,int>,array<int,2>> at[2]; int n=0;
  for(int h=0;h<2;h++)for(int a=0;a<13;a++){int b=0;while(b<13){
    auto I=[&](int k){return h?in(k,a):in(a,k);}; if(!I(b)){b++;continue;}
    int e=b;while(e<13&&I(e))e++;
    if(e-b>1){L[n]=e-b;for(int k=b;k<e;k++)at[h][h?make_pair(k,a):make_pair(a,k)]={n,k-b};n++;} b=e;}}
  assert(n==32);
  for(int s=0;s<32;s++)slotc[s].assign(L[s],{-1,0});
  for(auto&[c,x]:at[0])if(at[1].count(c)){auto y=at[1][c];slotc[x[0]][x[1]]=y;slotc[y[0]][y[1]]=x;}
}
struct St{B c[32];bool done[32]={};int word[32];};
bool put(St&s,int k,int w,vector<pair<int,B>>*undo=0){
  s.done[k]=1;s.word[k]=w;
  for(int i=0;i<L[k];i++){auto[q,p]=slotc[k][i];if(q<0||s.done[q])continue;
    if(undo)undo->push_back({q,s.c[q]}); auto&m=M[L[q]][p][W[L[k]][w][i]-'a'];u any=0;
    for(size_t j=0;j<m.size();j++)any|=(s.c[q][j]&=m[j]); if(!any)return false;}
  return true;}
int pick(St&s){int b=-1,bn=INT_MAX;for(int k=0;k<32;k++)if(!s.done[k]){int n=cnt(s.c[k]);if(n<bn)bn=n,b=k;}return b;}
double nSym=0,nDist=0; // of the exact count: across words == down words in order; all 32 words different
double exact(St&s,int d){if(d==32){bool y=1;set<pair<int,int>>S;for(int k=0;k<32;k++){S.insert({L[k],s.word[k]});if(k<16)y&=s.word[k]==s.word[k+16];}
    nSym+=y;nDist+=S.size()==32;return 1;}int k=pick(s);double t=0;B c=s.c[k];
  for(size_t j=0;j<c.size();j++)for(u x=c[j];x;x&=x-1){int w=j*64+__builtin_ctzll(x);vector<pair<int,B>>un;
    if(put(s,k,w,&un))t+=exact(s,d+1); while(un.size()){s.c[un.back().first]=un.back().second;un.pop_back();}}
  s.done[k]=0;return t;}
int main(int c,char**v){setvbuf(stdout,0,_IONBF,0);build();long N=atol(v[2]);rng.seed(atol(v[3]));double keep=atof(v[4]);
  ifstream f(v[1]);string w;uniform_real_distribution<double>U;
  while(f>>w)if(w.size()>=3&&w.size()<=7&&all_of(w.begin(),w.end(),[](char a){return a>='a'&&a<='z';})&&U(rng)<keep)W[w.size()].push_back(w);
  double heur=0;                                       // Long-style estimate, position-specific
  for(int n=3;n<8;n++)for(int p=0;p<n;p++)for(int a=0;a<26;a++){M[n][p][a].assign(W[n].size()/64+1,0);
    for(size_t i=0;i<W[n].size();i++)if(W[n][i][p]==a+'a')M[n][p][a][i/64]|=1ull<<(i%64);}
  St z;for(int k=0;k<32;k++){z.c[k].assign(W[L[k]].size()/64+1,0);for(size_t i=0;i<W[L[k]].size();i++)z.c[k][i/64]|=1ull<<(i%64);
    heur+=log10(W[L[k]].size());}
  for(int k=0;k<32;k++)for(int i=0;i<L[k];i++){auto[q,p]=slotc[k][i];if(q>k){double s=0;
    for(int a=0;a<26;a++)s+=(double)cnt(M[L[k]][i][a])/W[L[k]].size()*cnt(M[L[q]][p][a])/W[L[q]].size();heur+=log10(s);}}
  printf("words");for(int n=3;n<8;n++)printf(" %d:%zu",n,W[n].size());printf("  heuristic log10 %.2f",heur);
  if(c>5){double e=exact(z,0);printf("  exact %.0f (symmetric %.0f, no repeats %.0f)\n",e,nSym,nDist);if(N==0)return 0;}
  vector<double> lw;vector<bool> dup;
  for(long t=0;t<N;t++){St s=z;double l=0;bool ok=1;
    for(int d=0;d<32&&ok;d++){int k=pick(s);double lam[7][26];
      for(int i=0;i<L[k];i++){auto[q,p]=slotc[k][i];for(int a=0;a<26;a++)lam[i][a]=(q<0||s.done[q])?1:cnt(s.c[q],M[L[q]][p][a]);}
      vector<pair<double,int>> cum;double T=0;
      for(size_t j=0;j<s.c[k].size();j++)for(u x=s.c[k][j];x;x&=x-1){int w=j*64+__builtin_ctzll(x);double g=1;
        for(int i=0;i<L[k];i++)g*=lam[i][W[L[k]][w][i]-'a'];if(g>0){T+=g;cum.push_back({T,w});}}
      if(T<=0){ok=0;break;} size_t i=lower_bound(cum.begin(),cum.end(),make_pair(U(rng)*T,-1))-cum.begin();
      if(i==cum.size())i--;double g=cum[i].first-(i?cum[i-1].first:0);l+=log(T/g);ok=put(s,k,cum[i].second);}
    if(ok){lw.push_back(l);set<pair<int,int>>S;for(int k=0;k<32;k++)S.insert({L[k],s.word[k]});dup.push_back(S.size()<32);}}
  if(lw.empty()){printf("  SIS: no fill in %ld tries\n",N);return 0;}
  double m=*max_element(lw.begin(),lw.end()),a=0,b=0,dd=0;for(size_t i=0;i<lw.size();i++){double x=exp(lw[i]-m);a+=x;b+=x*x;if(dup[i])dd+=x;}
  double mean=a/N,se=sqrt((b/N-mean*mean)/N);
  printf("  SIS log10 %.3f (rel SE %.1f%%, ESS %.0f, completed %zu/%ld, repeat-word share %.2f)\n",(m+log(mean))/log(10),100*se/mean,a*a/b,lw.size(),N,dd/a);
}
