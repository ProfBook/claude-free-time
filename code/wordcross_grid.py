# Wynne's 1913 grid as data (reconstructed, see notes/21); run directly to check every entry against a word list.
import sys
A={0:(6,"R"),1:(5,"FUN"),2:(4,"SALES"),3:(3,"RECEIPT"),4:(2,"MERE FARM"),5:(1,"DOVE   RAIL"),6:(0,"MORE     DRAW"),7:(1,"HARD   TIED"),8:(2,"LION SAND"),9:(3,"EVENING"),10:(4,"EVADE"),11:(5,"ARE"),12:(6,"D")}
g=[[' ']*13 for _ in range(13)]
for r,(c,s) in A.items():
  for i,ch in enumerate(s): g[r][c+i]=ch
def runs(h):
  out=[]
  for r in range(13):
    cur=[]
    for c in range(14):
      cell=(r,c) if h else (c,r)
      if c<13 and g[cell[0]][cell[1]]!=' ': cur.append(cell)
      else:
        if len(cur)>1: out.append(cur)
        cur=[]
  return out
ac,dn=runs(1),runs(0)
w=lambda s:''.join(g[r][c] for r,c in s)
if __name__=='__main__':
  for r in g: print(' '.join(r))
  W=set(open(sys.argv[1]).read().split())
  for s in (ac,dn): print([(w(x),w(x).lower() in W) for x in s])
  cells={x for s in ac+dn for x in s}; a={x for s in ac for x in s}; d={x for s in dn for x in s}
  print(len(cells),len(ac),len(dn),'unchecked',cells-(a&d))
