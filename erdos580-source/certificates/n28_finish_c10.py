from n28_cycle_audit import *
def final():
    k=14;b=inventory(k); out=[]
    for i,c in [(17,10),(17,11),(92,10)]:
        F=core(b[i][0]);ee,clauses=core_clauses(F,k,c,3)
        steps=prove(ee,clauses,45-c,100000)
        assert steps>0
        out.append([i,c,len(ee),dict(Counter(h.bit_count() for h in clauses)),steps])
    G=b[67][0];F=core(G)
    assert len(F)==11 and sum(len(v)==3 for v in G.values())==1
    x=next(x for x,n in G.items() if len(n)==3)
    assert sorted(len(p)-1 for p in paths(G,x) if len(G[p[-1]])==1)==[4,4,5]
    good=[]
    for A in range(1<<10):
        if all(not((A>>x)&1 and (A>>((x+d)%10))&1) for x in range(10) for d in (4,5)):good.append(A)
    assert len(good)==81 and max(a.bit_count() for a in good)==4
    for z in range(9):
        assert z+(18-z)//3<14
    print(out);print("SPIDER",len(good),max(a.bit_count() for a in good))
if __name__=="__main__":final()
