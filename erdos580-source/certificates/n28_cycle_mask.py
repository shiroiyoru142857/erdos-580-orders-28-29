def mask_classes(G,c):
    k=len(G);F=core(G);o=k-c;bound=[o]* (1<<c)
    for w in F:
        H=sub(F,set(F)-{w}); parts=[]
        seen=set(); singles=len(G[w])-len(F[w]); good=True
        for z in F[w]:
            comp=[p[-1] for p in paths(H,z)]
            if len(comp)==1:singles+=1;continue
            if any(len(H[x])>2 for x in comp):good=False;break
            a=next(x for x in comp if len(H[x])==1)
            seq=max(paths(H,a),key=len)
            parts.append((len(seq),seq.index(z)))
        if not good or sum(p[0] for p in parts)>c:continue
        marks=set()
        def put(j,used,req):
            if j==len(parts):marks.add((used,req));return
            n,t=parts[j]
            for i in range(c):
                for e in (1,-1):
                    vv=[(i+e*d)%c for d in range(n)]
                    mask=sum(1<<x for x in vv)
                    if used&mask:continue
                    put(j+1,used|mask,req|(1<<vv[t]))
        put(0,0,0)
        for used,req in marks:
            fre=((1<<c)-1)^req
            v=fre
            while True:
                A=v|req
                b=singles-(A&~used).bit_count()-1
                if b<bound[A]:bound[A]=max(-1,b)
                if not v:break
                v=(v-1)&fre
    out=[-1]*(c+1)
    for a,y in enumerate(bound):out[a.bit_count()]=max(out[a.bit_count()],y)
    return out
def degreecap(G,m):
    k=len(G);F=core(G);f=len(F);lam=max(len(G[x])-len(F[x]) for x in F)
    return min(k-1,max(f-1+lam,((k+1)*(f-2)+1)//2-m)-1)
def mask_possible(G,m,c,tables=None):
    k=len(G);o=k-c;U=degreecap(G,m);E=k*k-2*m
    raw=mask_classes(G,c) if tables is None else tables
    ranges=[min(v,U-x) for x,v in enumerate(raw)]
    # For each possible sum of C-incidences return max possible sum of O-inc.; zero-to-max all possible
    @lru_cache(None)
    def rec(rows,X):
        if rows==0:return 0 if not X else -100000
        return max([rec(rows-1,X-i)+b for i,b in enumerate(ranges) if b>=0 and i<=X] or [-100000])
    for i in range(c,c*(c-1)//2+1):
        for j in range(o*(o-1)//2+1):
            h=m-i-j
            if not(0<=h<=o*(c//2)):continue
            X=k*c-2*i-h
            if not(0<=X<=E and rec(k,X)>=E-X):continue
            return True
    return False

# Input: list [adj, [[m,[unruled circumferences]]...]]; requires n28_cycle_audit.py.
if __name__=="__main__":
 from n28_cycle_audit import *
 import sys,json
 data=json.load(open(sys.argv[1]));out=[]
 for adj,mc in data:
  G=dict(enumerate(adj));tabs={c:mask_classes(G,c) for c in set(c for m,cc in mc for c in cc)};row=[]
  for m,cc in mc:
   n=[c for c in cc if mask_possible(G,m,c,tabs[c])]
   if n:row.append((m,n))
  if row:out.append((adj,row))
 print(len(out),sum(len(row) for adj,row in out),file=sys.stderr);print(json.dumps(out,separators=(",",":")))
