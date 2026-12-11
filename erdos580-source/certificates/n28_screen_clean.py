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

if __name__=="__main__":
 import sys,json
 k=int(sys.argv[1]) if len(sys.argv)>1 else 14
 h=inventory(k)
 print(k,len(h),sum(len(ms) for G,ms in h),file=sys.stderr)
 print(json.dumps([[list(map(list,G.values())),ms] for G,ms in h],separators=(",",":")))
