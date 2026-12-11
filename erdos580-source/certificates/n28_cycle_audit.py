from collections import Counter, defaultdict
from itertools import combinations, permutations
def canon(X):
    if len(X)==1:return '()'
    V=set(X); d={x:len(X[x]) for x in V}
    front=[x for x in V if d[x]==1]
    while len(V)>2:
        V.difference_update(front)
        q=[]
        for x in front:
            for y in X[x]:
                d[y]-=1
                if d[y]==1:q.append(y)
        front=q
    def lab(x,p):
        return '('+''.join(sorted(lab(y,x) for y in X[x] if y!=p))+')'
    return min(lab(x,-1) for x in V)
def enum(k):
    gs=[{0:()}]
    for n in range(1,k):
        t={}
        for G in gs:
            for x in G:
                H={**G,x:G[x]+(n,),n:(x,)}
                t.setdefault(canon(H),H)
        gs=t.values()
    return gs
def paths(G,x,p=-1):
    yield [x]
    for y in G[x]:
        if y!=p:
            for l in paths(G,y,x):yield [x]+l
def sub(G,X):return {x:tuple(y for y in G[x] if y in X) for x in X}
def P(k,a,b):return k*(a+b-2)-(a-1)*(b-1)
def leaf(k,a,b):return min(P(k,a,b),max(P(k,a-1,b),(a-1)*k+(k-a)*(b-1)))
def R(k,g,a,b):
    return k*g if g<b or k<a else (b-1)*k+(a-1)*g-(a-1)*(b-1)
def rows(G):
    k=len(G);r={x for x in G if len(G[x])==1};F=sub(G,set(G)-r);f=len(F)
    branch=[x for x in G if len(G[x])>=3]
    if not branch or (len(branch)==1 and sum(y not in r for y in G[branch[0]])<=2):return []
    dia=max(len(p)-1 for x in r for p in paths(G,x))
    if dia<=5:return []
    color={p[-1]:(len(p)%2) for p in paths(G,0)}
    l={x:len(G[x])-len(F[x]) for x in F};lam=max(l.values())
    lo,hi=2*k+1,(k*(f-2)-1)//2; infos=[]
    for s in (0,1):
        A={x for x in G if color[x]==s};B=set(G)-A;rb=B&r
        Q=sub(G,set(G)-rb);p,q=len(A),len(B-rb)
        W=P(k,p,q)
        if min(p,q)>=2:
            if any(len(Q[x])==1 for x in A):W=min(W,leaf(k,p,q))
            if any(len(Q[x])==1 for x in B-rb):W=min(W,leaf(k,q,p))
        a,b=len(A-r),len(B-r);parents=[x for x in B-r if l[x]]
        if min(a,b)>=2 and len(parents)==1 and len(F[parents[0]])==1:
            D=a+l[parents[0]]-1;W=min(W,max(P(k,a,b),k*D,(k-a+1)*D+(a-1)*(k-a)))
        lo=max(lo,(k*k-W+1)//2)
        a1=sum(len(F[x])!=1 for x in A-r)
        D=a+sum(l[x] for x in B-r)
        infos.extend((aa,b,D) for aa in {a,a1} if min(aa,b)>=1)
    def valid(m):
        E=k*k-2*m;U=min(k-1,max(f-1+lam,((k+1)*(f-2)+1)//2-m)-1)
        for aa,b,D in infos:
            if not any((not g or U>=D) and g*D<=E<=min(g*U,R(k,g,aa,b))+(k-g)*min(U,D-1) for g in range(k+1)):return False
        return True
    return [m for m in range(lo,hi+1) if valid(m)]
def inventory(k):
    entries=[]
    for G in enum(k):
        ms=rows(G)
        if ms:entries.append((G,ms))
    return entries
from itertools import product
from functools import lru_cache
import time
def core(G):return sub(G,{x for x in G if len(G[x])>1})
def keyedge(x,y):return (x,y) if x<y else (y,x)
def core_clauses(F,k,c,jmax):
    E=[(x,y) for x in F for y in F[x] if x<y]
    CE={keyedge(i,(i+1)%c) for i in range(c)}
    EE=[e for e in combinations(range(k),2) if e not in CE]
    I={e:i for i,e in enumerate(EE)};out=set()
    for j in range(jmax+1):
        for cut in combinations(E,j):
            h={x:[y for y in F[x] if keyedge(x,y) not in cut] for x in F}
            if max(map(len,h.values()))>2:continue
            pieces=[];used=set()
            for x in h:
                if x in used or len(h[x])>1:continue
                u,p=x,-1;path=[]
                while True:
                    path.append(u);used.add(u)
                    n=next((y for y in h[u] if y!=p),None)
                    if n==None:break
                    p,u=u,n
                pieces.append(path)
            pieces.sort(key=len,reverse=True)
            if sum(len(pp) for pp in pieces if len(pp)>1)>c:continue
            pp=pieces[0];mp={v:i for i,v in enumerate(pp)}
            def put(i,occupied):
                if i==len(pieces):
                    es=tuple(keyedge(mp[u],mp[v]) for u,v in cut)
                    if any(e in CE for e in es):return
                    for shift in range(c):
                        for sg in (1,-1):
                            def rot(x):return (shift+sg*x)%c if x<c else x
                            out.add(sum(1<<I[keyedge(rot(x),rot(y))] for x,y in es))
                    return
                pp=pieces[i]
                if len(pp)==1:
                    for v in range(k):
                        if (1<<v)&occupied:continue
                        mp[pp[0]]=v;put(i+1,occupied|1<<v)
                else:
                    for v in range(c):
                        for d in (1,-1):
                            vv=[(v+d*z)%c for z in range(len(pp))]
                            mask=sum(1<<x for x in vv)
                            if mask&occupied:continue
                            mp.update(zip(pp,vv));put(i+1,occupied|mask)
            put(1,(1<<len(pp))-1)
    for u in range(c,k):
        for x in range(c):
            y=(x+1)%c
            out.add(1<<I[keyedge(x,u)]|1<<I[keyedge(y,u)])
    if jmax>=3:
        for u,v in permutations(range(c,k),2):
            for x in range(c):
                for d in [1,2]:
                    y=(x+d)%c
                    out.add(1<<I[keyedge(x,u)]|1<<I[keyedge(u,v)]|1<<I[keyedge(v,y)])
    return EE,out
def ids(q):
    while q:
        b=q&-q;yield b.bit_length()-1;q^=b
def prove(EE,clauses,target,budget=15000):
    n=len(EE);allm=(1<<n)-1
    if 0 in clauses:return 1
    for h in clauses:
        if h.bit_count()==1:allm&=~h
    C=[h for h in clauses if h&allm==h and h.bit_count()>=2]
    bad=[0]*n; tern=[[] for i in range(n)]
    for h in C:
        if h.bit_count()==2:
            for v in ids(h):bad[v]|=h^(1<<v)
        else:
            for v in ids(h):tern[v].append(h^(1<<v))
    count=0
    class Inconclusive(Exception):pass
    def dfs(A,S,sz):
        nonlocal count
        count+=1
        if count>budget:raise Inconclusive
        if sz>=target:return False
        Q=A;groups=[]
        while Q:
            R=Q;g=[]
            while R:
                b=R&-R;v=b.bit_length()-1;g.append(v);Q^=b;R&=bad[v]
            groups.append(g)
        for i in reversed(range(len(groups))):
            if sz+i+1<target:return True
            for v in reversed(groups[i]):
                b=1<<v;A^=b;P=A&~bad[v];ok=True
                for h in tern[v]:
                    r=h&~S
                    if r==0:ok=False;break
                    if r&(r-1)==0:P&=~r
                if ok and not dfs(P,S|b,sz+1):return False
        return True
    try:return count+1 if dfs(allm,0,0) else 0
    except Inconclusive:return -1
def collect(k):
    d={}
    for G,ms in inventory(k):
        F=core(G); sig=canon(F)
        if sig not in d:d[sig]=(F,[])
        d[sig][1].append((G,ms))
    return d
def circ_cap(k,c):
    if c<=2:return k-1
    dp=[0]*k
    for j in range(1,k):
        for u in range(1,j+1):
            b=u+1
            if b<=c: cap=b*(b-1)//2
            elif c==3:continue
            else:cap=max((c+1-t)*(c-t)//2+t*(b-c-1+t) for t in (2,c//2))
            dp[j]=max(dp[j],dp[j-u]+cap)
    return dp[-1]
def batch(k,d,which=range(1000),jmax=2,budget=10000):
    for ix,(sig,(F,ls)) in enumerate(d.items()):
        if ix not in which:continue
        ms=sorted(set.union(*(set(m) for _,m in ls)))
        fac=[]; start=time.monotonic()
        for c in range(3,k+1):
            cap=circ_cap(k,c)
            if cap<min(ms):
                fac.append((c,cap));continue
            EE,C=core_clauses(F,k,c,jmax)
            lo=min(ms)-1;hi=min(cap,max(ms))+1
            while hi>lo+1:
                mid=(hi+lo)//2
                p=prove(EE,C,mid-c,budget)
                if p>0:hi=mid
                else:lo=mid
            fac.append((c,hi-1))
        print(ix,len(ls),len(F),fac,round(time.monotonic()-start,1),flush=True)
def audit():
    k=14;d=collect(k); total=close=treecount=0;rem=[]
    for sig,(F,ls) in d.items():
        minm=min(min(ms) for G,ms in ls); maxm=max(max(ms) for G,ms in ls)
        caps=[]
        for c in range(3,k+1):
            cap=circ_cap(k,c)
            if cap>=minm:
                EE,C=core_clauses(F,k,c,2)
                lo,hi=minm-1,min(cap,maxm)+1
                while hi>lo+1:
                    mid=(hi+lo)//2
                    if prove(EE,C,mid-c,10000)>0:hi=mid
                    else:lo=mid
                cap=hi-1
            caps.append(cap)
        for G,ms in ls:
            new=[m for m in ms if m<=max(caps)]
            total+=len(ms);close+=len(ms)-len(new);treecount+=not new
            if new:rem.append([list(map(list,G.values())),[[m,[c for c in range(3,k+1) if m<=caps[c-3]]] for m in new]])
    print(total,close,treecount,len(rem))
    return rem

if __name__=="__main__":
 import json
 print(json.dumps(audit(),separators=(",",":")))
