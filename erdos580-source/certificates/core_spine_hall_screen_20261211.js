console.log((() => {
const ck=(b,m)=>{if(!b)throw Error(m)};
const canon=(A)=>{
 const n=A.length,deg=A.map(a=>a.length);let Q=deg.flatMap((d,i)=>d<=1?[i]:[]),l=0,rest=n;
 while(rest>2){const len=Q.length-l;ck(len>0,"centers");for(let s=0;s<len;s++){const u=Q[l++];deg[u]=0;rest--;
   for(const v of A[u])if(deg[v]>0&&--deg[v]===1)Q.push(v);
 }}
 const rec=(u,p)=>"("+A[u].filter(v=>v!==p).map(v=>rec(v,u)).sort().join("")+")";
 return Q.slice(l).map(u=>rec(u,-1)).sort()[0];
};
const mk=nmax=>{let curr=[[[]]], list={1:curr};for(let n=2;n<=nmax;n++){const nxt=new Map();
  for(const A of curr)for(let v=0;v<n-1;v++){const B=A.map(es=>es.slice());B.push([v]);B[v].push(n-1);const key=canon(B);if(!nxt.has(key))nxt.set(key,B);}
  curr=[...nxt.values()];list[n]=curr;
 }return list;};
function bfs(A,u){const a=Array(A.length).fill(-1),Q=[u];a[u]=0;for(let i=0;i<Q.length;i++)for(let v of A[Q[i]])if(a[v]<0){Q.push(v);a[v]=a[Q[i]]+1;}return a;}
function info(A){
 const k=A.length,L=A.map((N,i)=>N.length===1?i:-1).filter(i=>i>=0),F=A.map((N,i)=>N.length!==1?i:-1).filter(i=>i>=0),C=bfs(A,0).map(t=>t%2),a=C.filter(x=>x===0).length,b=k-a;
 const lam=A.map(N=>N.filter(v=>L.includes(v)).length),r=L.length,f=k-r, dp=Math.max(...bfs(A,0)),u0=bfs(A,0).indexOf(dp),diam=Math.max(...bfs(A,u0));
 const bs=A.map((e,i)=>e.length>=3?i:-1).filter(x=>x>=0);
 const ps=bs.length===0 || (bs.length===1&&A[bs[0]].filter(v=>A[v].length>=2).length<=2);
 const ellMax=Math.max(...F.map(i=>lam[i]),0), fa=F.filter(i=>C[i]===0).length,fb=f-fa;
 let le=[f,-1],al=0, maxEx=0, lamEx=Array(f+1).fill(-1);lamEx[0]=0;
 const Fset=new Set(F),idx=new Map(F.map((v,j)=>[v,j])),mask=F.map(v=>A[v].filter(u=>Fset.has(u)).reduce((s,j)=>s|(1<<idx.get(j)),0));
 for(let t=1;t<2**f;t++){let ct=0,sv=0,ex=0,ok=true;
  for(let j=0;j<f;j++)if((t>>j)&1){if(t&mask[j]){ok=false;break;}ct++;sv+=lam[F[j]];ex+=Math.max(0,lam[F[j]]-1);}
  if(ok){lamEx[ct]=Math.max(lamEx[ct],sv);maxEx=Math.max(ex,maxEx);al=Math.max(al,ct);}
 }
 return {A,k,L,F,C,a,b,lam,r,f,diam,ps,ellMax,fa,fb,al,maxEx,lamEx};
}
const P=(k,a,b)=>k*(a+b-2)-(a-1)*(b-1);
const LR=(k,a,b)=>Math.min(P(k,a,b),Math.max(P(k,a-1,b),(a-1)*k+(k-a)*(b-1)));
const R=(k,g,a,b)=>g<b||k<a?k*g:(b-1)*k+(a-1)*g-(a-1)*(b-1);
const ceil=(n,d)=>Math.floor((n+d-1)/d);
const CAP=(I,m)=>Math.min(I.k-1,Math.max(I.f-1+I.ellMax,ceil((I.k+1)*(I.f-2),2)-m)-1);
function baseline(I,enhance=false) {
 const {A,k,L,F,C,lam,f,r,diam,ps}=I;
 if(diam<=5||ps||f<3)return [];
 let lower=2*k+1,upper=Math.floor((k*(f-2)-1)/2),tests=[];
 for(let side of [0,1]){
   const allowed=new Set(A.map((es,i)=>(C[i]!==side&&es.length===1)?-1:i).filter(i=>i>=0));
   const a=[...allowed].filter(v=>C[v]===side).length,b=allowed.size-a;
   let W=P(k,a,b);
   if(a>=2&&b>=2){
      if([...allowed].some(v=>C[v]===side&&A[v].filter(x=>allowed.has(x)).length===1))W=Math.min(W,LR(k,a,b));
      if([...allowed].some(v=>C[v]!==side&&A[v].filter(x=>allowed.has(x)).length===1))W=Math.min(W,LR(k,b,a));
   }
   lower=Math.max(lower,ceil(k*k-W,2));
   const fa=F.filter(v=>C[v]===side).length,fb=f-fa,parents=F.filter(v=>C[v]!==side&&lam[v]>0);
   const degF=v=>A[v].filter(u=>A[u].length!==1).length;
   if(fa>=2&&fb>=2&&parents.length===1&&degF(parents[0])===1){
      const D=fa+lam[parents[0]]-1,M=Math.max(k*D,(k-fa+1)*D+(fa-1)*(k-fa));
      lower=Math.max(lower,ceil(k*k-Math.max(P(k,fa,fb),M),2));
   }
   const t=parents.reduce((s,v)=>s+lam[v],0),D=fa+t;
   {
    tests.push([D,fa,fb]);
    const fa1=F.filter(v=>C[v]===side&&degF(v)>1).length;
    if(fa1>=1&&fb>=1)tests.push([D,fa1,fb]);
   }
 }
 const vals=[];
 for(let m=lower;m<=upper;m++){
   const E=k*k-2*m;let U=CAP(I,m);if(enhance){const t=spine(I);if(t>-500)U=Math.min(U,Math.max(I.f-t,ceil((I.k+1)*(I.f-2),2)-m+Number(t>=2&&(I.k+1)%(I.f-1)===0))-1);}if(E>k*U)continue;
   if(!tests.every(([D,a,b])=>{
      const V=Math.min(U,D-1);for(let g=0;g<=(U<D?0:k);g++)
       if(g*D<=E && E<=g*U+(k-g)*V && E<=Math.min(g*U,R(k,g,a,b))+(k-g)*V)return true;
      return false;
   }))continue;
   vals.push(m);
 }
 return vals;
}

function spine(I){
 const {F,A,lam,f}=I,Fset=new Set(F);let t=Infinity;
 for(let v of F)if(lam[v]>0){
  const nn=A[v].filter(u=>Fset.has(u));
  if(nn.length!==1||lam[nn[0]]>0)return -1000;
  let prev=v,cur=nn[0],q=0;
  while(lam[cur]===0){
   const N=A[cur].filter(u=>Fset.has(u)&&u!==prev);
   if(N.length!==1)break;
   q++;prev=cur;cur=N[0];
  }
  const end=A[cur].filter(u=>Fset.has(u)).length;t=Math.min(t,1-lam[v]+Math.max(1,q+(lam[cur]===0&&end>=3?1:0)));
 }
 return Number.isFinite(t)?t:-1000;
}
function prefixBound(I,m){
 const {k,f,al,lamEx}=I,U=CAP(I,m),E=k*k-2*m;
 const s=Array(al+1).fill(0);for(let i=1;i<=al;i++)s[i]=f-i+lamEx[i];
 const answers=[];
 for(let t=0;t<=k;t++){
  const sumCap=ceil((k+t)*(f-2),2)-1-m;
  const lo=Array(k).fill(0);
  for(let u=1;u<=Math.min(t,al);u++)lo[t-u]=Math.max(lo[t-u],s[u]);
  for(let i=k-2;i>=0;i--)lo[i]=Math.max(lo[i],lo[i+1]);
  const fs=t===k?[0]:Array.from({length:Math.min(t+1,al)},(_,i)=>i+1);
  for(let u of fs){
    const p=t+1-u,hi=Array.from({length:k},(_,i)=>t===k||i<p?U:Math.min(U,s[u]-1));
    const ws=t===0?[0]:Array.from({length:U+1},(_,i)=>i);
    for(let w of ws){
       let low=0,up=0,tail=0,valid=true;
       for(let i=0;i<k;i++){
          let lo0=Math.max(lo[i],i<t?w:0),hi0=Math.min(hi[i],i===t-1?w:i>=t&&t>0?w:U);
          if(lo0>hi0){valid=false;break;}
          if(i<t){low+=lo0;up+=hi0;}else tail+=hi0;
       }
       if(!valid||low>sumCap)continue;
       answers.push(Math.min(sumCap,up)+tail);
    }
  }
 }
 return Math.max(-1,...answers);
}
const by=mk(14),summary=[];
for(let k of [11,12,13,14]){
 let tr=0,rs=0,removed=0,typ=0,closed=[],spRemoved=0,spClass=0,maxT=0,gone=[];for(const A of by[k]){
   const I=info(A),val=baseline(I);if(!val.length)continue;
   tr++;rs+=val.length;const newv=baseline(I,true);spRemoved+=val.length-newv.length;for(let m of val)if(!newv.includes(m))gone.push([canon(A),m,spine(I),I.f]);if(spine(I)>-500)spClass++;maxT=Math.max(maxT,spine(I));const keep=val.filter(m=>prefixBound(I,m)>=k*k-2*m);
   removed+=val.length-keep.length;if(!keep.length){typ++;closed.push([canon(A),val]);}
 }
 summary.push({k,total:by[k].length,tr,rs,removed,typ,spRemoved,spClass,maxT,gone,closed:closed.slice(0,8)});
}
return summary;
})());