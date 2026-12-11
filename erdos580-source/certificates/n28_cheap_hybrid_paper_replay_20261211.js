// Node.js: node this_file.js n28_rows.json
const filter=R=>{
const c2=n=>n*(n-1)/2, rect=(k,g,a,b)=>g<b||k<a?k*g:(b-1)*k+(a-1)*(g-b+1);
let killers=[],left=[],nt=0,rem=0;
for(let id=0;id<R.length;id++){
 const [T,M]=R[id],k=T.length,F=T.map((v,i)=>v.length>1?i:-1).filter(i=>i>=0),f=F.length;
 const s=new Set(F),ell=T.map(v=>v.filter(w=>!s.has(w)).length),coreDeg=T.map(v=>v.filter(w=>s.has(w)).length);
 const color=Array(k).fill(-1); color[0]=0;const q=[0];
 for(let u of q)for(let v of T[u])if(color[v]<0){color[v]=1-color[u];q.push(v);}
 const kept=[];
 for(const m of M){
  nt++;const E=k*k-2*m,lmax=Math.max(...F.map(v=>ell[v]));
  const U=Math.min(k-1,Math.max(f-1+lmax,Math.ceil((k+1)*(f-2)/2)-m)-1);
  let kill=null;
  for(let side=0;side<2&&!kill;side++){
   const a=F.filter(v=>color[v]===side).length,C=F.filter(v=>color[v]!==side),b=C.length,tAll=C.reduce((g,v)=>g+ell[v],0);
   for(const w of C)if(ell[w]&&!kill){
    const D0=a+tAll-ell[w],D1=a+tAll,j=coreDeg[w],v0=Math.min(U,D0-1),V=Math.min(U,D1-1);
    let live=false;
    for(let g0=0;g0<=k;g0++)if((!g0||U>=D0)&&g0*D0<=E&&E<=(k-g0)*v0+Math.min(g0*U,rect(k,g0,a,b))){live=true;break;}
    if(live)continue;
    for(let x=a;!live&&x<=k;x++){
     const hx=Math.min(c2(x),Math.floor(x*(f-2)/2));
     const Mx=Math.min(2*m,m+hx,x*(k-1),j===1?x*(D0-1):k*k);
     if(E<k*x-Mx)continue;
     const W=Math.min(U,k-x+j-1);
     for(let g=0;g<=k-b;g++)if((!g||W>=D1)&&g*D1<=E&&E<=g*W+(k-g)*V&&g*(x-j+1)+(k-g)*Math.max(0,x-D1+1)<=Mx){live=true;break;}
    }
    if(!live)kill=[id,m,side,w];
   }
  }
  if(kill)killers.push(kill);else{kept.push(m);rem++;}
 }
 if(kept.length)left.push([id,kept]);
}
return {total:nt,remaining:rem,acceptingTrees:left.length,killers,left};
};
const r=filter(JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8')));
if(r.total!==1016||r.killers.length!==132||r.remaining!==884||r.acceptingTrees!==113)throw Error('replay mismatch');
console.log(JSON.stringify(r));
