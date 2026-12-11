from n28_cycle_audit import *
def templates(G,maxr=2):
    k=len(G); F=core(G)
    poss=[u for u in F if len(G[u])==2]
    for r in range(maxr+1):
        for W0 in combinations(poss,r):
            W=set(W0)
            if any(u in W for v in W for u in G[v]):continue
            V=(set(F)-W)|set(u for x in W for u in G[x]); es=tuple((u,v,0) for u in F for v in F[u] if u<v and u in V and v in V)+tuple((*G[u],1) for u in W)
            if len(es)!=len(V)-1:raise ValueError
            nb={v:[] for v in V}
            for u,v,b in es:nb[u].append((v,b));nb[v].append((u,b))
            # start at centroid of each suppressed tree, expand hardest children first
            def wt(u,p):return 1+sum(wt(v,u) for v,b in nb[u] if v!=p)
            x=min(V,key=lambda u:max([wt(v,u) for v,b in nb[u]] or [0]))
            seq=[(x,-1,0)]
            def go(u,p):
                for v,b in sorted(nb[u],key=lambda q:(-wt(q[0],u) if q[0]!=p else 0,q[1])):
                    if v==p:continue
                    seq.append((v,u,b));go(v,u)
            go(x,-1);yield r,seq
def blockenv(k,sizes,attach):
    J=set();V=0
    for b,at in zip(sizes,attach):
        n=b-(at>=0)
        group=list(range(V,V+n))+([at] if at>=0 else [])
        J.update(keyedge(u,v) for u,v in combinations(group,2));V+=n
    assert V<=k
    return J
def exact_cover(G,domain,m,forced=(),budget=5000):
    k=len(G);K=(1<<k)-1;ee=list(combinations(range(k),2));ei={e:i for i,e in enumerate(ee)}
    idx=lambda x,y:ei[keyedge(x,y)]
    fixed=sum(1<<ei[e] for e in forced); J=sum(1<<ei[e] for e in domain)
    ts=list(templates(G,2));cache={};count=0
    def copy(t,H):
        adj=[0]*k
        for i in ids(H):
            x,y=ee[i];adj[x]|=1<<y;adj[y]|=1<<x
        deg=[a.bit_count() for a in adj]
        # components exact sizes for H-only first
        size=[0]*k;vset=K
        while vset:
            S=F=vset&-vset
            while F:
                N=0
                for v in ids(F):N|=adj[v]
                F=N&~S;S|=F
            for v in ids(S):size[v]=S.bit_count()
            vset&=~S
        twin=[sum(1<<y for y in range(k) if (adj[x]^adj[y])&~((1<<x)|(1<<y))==0) for x in range(k)]
        dmin=min(deg)
        for r,seq in t:
            if r and min(deg)*2>k-r:continue
            virt=[sum(1<<j for j in range(k) if i!=j and deg[i]+deg[j]<=k-r) for i in range(k)] if r else []
            maps={}; maxsize=len(seq)
            def go(j,used,edges):
                if j==len(seq):return edges
                v,p,b=seq[j]
                if p==-1:options=K if r else sum(1<<x for x in range(k) if size[x]>=maxsize)
                else:options=(virt if b else adj)[maps[p]]&~used
                while options:
                    x=(options&-options).bit_length()-1;options&=~twin[x]
                    maps[v]=x
                    ok=go(j+1,used|1<<x, edges if b or p==-1 else edges|1<<idx(x,maps[p]))
                    if ok is not None:return ok
                return None
            a=go(0,0,0)
            if a is not None:return a
        return None
    def proof(H):
        nonlocal count
        if H.bit_count()<m:return True
        if H in cache:return cache[H]
        count+=1
        if count>budget:return False
        witness=copy(ts,H)
        if witness==None:return False
        ok=all(proof(H^(1<<i)) for i in ids(witness&~fixed))
        cache[H]=ok
        return ok
    return proof(J),count
def env_cases(c,m):
    k=14
    def cap(b):
        if b<=c:return b*(b-1)//2
        return max((c+1-t)*(c-t)//2+t*(b-c-1+t) for t in (2,c//2))
    def weights(parts,rem):
        if parts and sum(cap(s+1) for s in parts)>=m and max(parts)>=c-1:yield tuple(x+1 for x in parts)
        for u in range(parts[-1] if parts else 1,rem+1):yield from weights(parts+[u],rem-u)
    for sizes in weights([],k-1):
        if sizes==(14,):continue
        assert max(sizes)==c, ('nontrivial block bigger than cycle',c,m,sizes)
        # Root one block of order c (must contain longest cycle). All orderings of rest allow parent-before-child.
        for order in set(permutations(sizes[:-1])):
            def go(sizes_sofar,ats,p):
                if len(ats)==len(order)+1:
                    yield blockenv(k,sizes_sofar,ats);return
                b=order[len(ats)-1]
                if p+b<=k:yield from go(sizes_sofar+[b],ats+[-1],p+b)
                if p+b-1<=k:
                    for x in (range(1) if len(ats)==1 else range(p)):
                        yield from go(sizes_sofar+[b],ats+[x],p+b-1)
            yield from go([c],[-1],c)
def auditenv(rows,base,budget=5000):
    out=[];stat=Counter()
    for i,m,cs in rows:
        G=base[i][0];r=[]
        for c in cs:
            if c not in (8,9):r.append(c);continue
            if c==9 and m<=47: spanning=True
            else:spanning=False # c8 spanning 2conn excluded by FKLV and VC<=4, c9 m>=48 by Kopylov
            C=[keyedge(x,(x+1)%c) for x in range(c)]
            worst=0;ok=True
            for J in env_cases(c,m):
                p,n=exact_cover(G,J,m,C,budget=budget);worst=max(worst,n)
                if not p:ok=False;break
            stat[(c,ok)]+=1
            if not ok or spanning:r.append(c)
        if r:out.append((i,m,r))
    return out,stat

if __name__=="__main__":
 import sys,json
 rows=json.load(open(sys.argv[1]));base=inventory(14);out,stat=auditenv(rows,base,12000)
 print(stat, file=sys.stderr);print(json.dumps(out,separators=(",",":")))
