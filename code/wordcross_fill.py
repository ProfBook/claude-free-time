# Search for new fills of Wynne's grid with a fixed ring of four 7-letter words and FUN at the top.
# Needs z2.5.txt in the working directory: npm word-list 4.1.0, 3-7 letters, wordfreq Zipf >= 2.5.
BL=set('carr matt paul barca ames hades dod dak spec sped mak mater kudo mae eds des las les los san von van ana dan ben sam tom tim jim joe ian lee kim ann sue una ali abe hong chang nazi rape slut dago cert deli wis elk ret ops reps ans ens els ems ins dis mas pas tae tem sen res ted med fer ser est sri ave dee dal mal sal hon mon son gaur ers ors urd mir dona donna das dar rand euro meng'.split())
import random,sys
from wordfreq import zipf_frequency as z
from wordcross_grid import ac,dn,w
slots=ac+dn; old={w(s).lower() for s in slots}-{'fun'}
words=[x for x in open('z2.5.txt').read().split() if x not in old and x not in BL]
Z={x:z(x,'en') for x in words}; by={}
for x in words: by.setdefault(len(x),[]).append(x)
at={}
for i,s in enumerate(slots):
  for p,c in enumerate(s): at.setdefault(c,[]).append((i,p))
def fit(i,g,T):
  s=slots[i];pat=[g.get(c) for c in s]
  return [x for x in by[len(s)] if Z[x]>=T and all(a is None or a==b for a,b in zip(pat,x))]
def solve(g,done,T,rng,budget):
  if budget[0]<=0: return None
  budget[0]-=1
  todo=[i for i in range(32) if i not in done]
  if not todo: return done
  best=None
  for i in todo:
    f=[x for x in fit(i,g,T) if x not in done.values()]
    if not f: return None
    if best is None or len(f)<len(best[1]): best=(i,f)
  i,f=best; f.sort(key=lambda x:-Z[x]+rng.random()*1.5)
  for x in f[:25]:
    g2=dict(g); g2.update(zip(slots[i],x))
    r=solve(g2,{**done,i:x},T,rng,budget)
    if r: return r
idx={''.join(map(str,s[0]))+('a' if i<16 else 'd'):i for i,s in enumerate(slots)}
def seed(fun):
  d={}
  for i,s in enumerate(slots):
    if len(s)==7: d[i]={(0,3):'degrees',(0,9):'eclipse',(1,3):'daytime',(1,9):'sunrise'}[(0,s[0][0]) if i<16 else (1,s[0][1])]
  if fun: d[0]='fun'
  g={}
  for i,x in d.items(): g.update(zip(slots[i],x))
  return g,d
seen={}
for fun in (1,):
 for T in (3.2,2.9,2.7,2.5):
  for sd in range(60):
    g,d=seed(fun); r=solve(g,d,T,random.Random(sd),[500])
    if r: seen[tuple(r[i] for i in range(32))]=(fun,T,sum(Z[x] for x in r.values()),min(Z.get(x,9) for x in r.values()))
  if len(seen)>25: break
for k,v in sorted(seen.items(),key=lambda t:-t[1][2])[:30]: print(v,' '.join(k[:16]),'|',' '.join(k[16:]))
