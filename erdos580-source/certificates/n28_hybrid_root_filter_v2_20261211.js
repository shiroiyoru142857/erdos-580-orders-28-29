// Node: node this_file.js n28_rows.json
const filter=R=>{
 const C2=n=>n<=1?0:n*(n-1)/2, Rct=(k,g,a,b)=>(g<b||k<a)?k*g:(b-1)*k+(a-1)*g-(a-1)*(b-1);
 function corePossibleFail(k,E,U,D,a,b){
  let v=Math.min(U,D-1);
  for(let g=0;g<=k;g++){if(g&&U<D)break;if(g*D<=E&&E<=(k-g)*v+Math.min(g*U,Rct(k,g,a,b)))return true;}
  return false;
 }
 function roots(k,E,m,U,a,b,c,t0,l,hard){
  let ext=hard===2, strong=hard===1;
  let D1=a+t0+l, D0=a+t0+Number(strong||ext&&t0>0), a0=a+Number(strong);
  if(corePossibleFail(k,E,U,D0,a0,b))return false;
  if(a0>k||b>k)return true;
  const V=Math.min(U,D1-1);
  for(let x=a0;x<=k;x++){
   const fa=Math.max(0,a+b-2), Hx=Math.min(C2(x),Math.floor(x*fa/2)),Hy=Math.min(C2(k-x),Math.floor((k-x)*fa/2)), cut=Math.min(x,k*(c-1),k-x); 
   const crossCap=Math.min(x*(k-x),(k-x)*(c-1));
   let miss=strong?k*(c-1):Math.min(2*m,m+Hx,x*(k-1));
   if(ext)miss=Math.min(miss,2*Hx+crossCap);
   if(!strong&&!ext&&c===1)miss=Math.min(miss,x*(a+t0-1));
   if(E<k*x-miss||strong&&m>Hy+k*(c-1)||ext&&m>Hx+Hy+crossCap)continue;
   const highU=Math.min(U,k-x+c-1);
   for(let g=0;g<=k-b;g++){
    if(g&&highU<D1)break;
    if(g*D1>E||g*(x-c+1)+(k-g)*Math.max(0,x-D1+1)>miss)continue;
    if(E<=g*highU+(k-g)*V)return false;
   }
  }return true;
 }
 function multiple(k,E,m,U,a,b,t0,ls){
  const u=ls.length,D0=a+u+t0;
  if(corePossibleFail(k,E,U,D0,a+u,b))return false;
  if(a+u>k||b>k)return true;
  let x=a+u;
  if(E<x*(k-u+1)||m>C2(k-x)+x*(u-1))return true;
  ls=[...ls].sort((a,b)=>b-a); const ps=Array(u+1).fill(0);for(let j=u-1;j>=0;j--)ps[j]=ps[j+1]+ls[j];
  for(let h=0;h<u;h++){
   if(E<k-h+(x-1)*(k-u+1))continue;
   for(let i=1;i<=u-h;i++){
    let D=a+h+t0+ps[h+i-1],ga=h+i-1,v=Math.min(U,D-1);
    if(E<=ga*U+(k-ga)*v)return false;
   }
  }
  return true;
 }
 const out={before:0,after:0,oldRows:R.length,types:0, modes:{},killed:[],rest:[]};
 for(let j=0;j<R.length;j++){
  let [T,ms]=R[j],k=T.length,core=T.map((ns,i)=>ns.length>1?i:-1).filter(i=>i>=0),is=new Set(core),f=core.length;
  let col=Array(k).fill(-1),q=[0];col[0]=0;for(let i=0;i<q.length;i++)for(let n of T[q[i]])if(col[n]<0){col[n]=1-col[q[i]];q.push(n);}
  const ell=T.map(ns=>ns.filter(i=>!is.has(i)).length),c=T.map(ns=>ns.filter(i=>is.has(i)).length),left=[];
  for(let m of ms){out.before++;let E=k*k-2*m,U=Math.min(k-1,Math.max(f-1+Math.max(...core.map(i=>ell[i])),Math.ceil((k+1)*(f-2)/2)-m)-1);
   let elim=null;
   for(let side=0;side<=1&&!elim;side++){
    const A=core.filter(i=>col[i]===side),B=core.filter(i=>col[i]!==side), a=A.length,b=B.length,t=B.reduce((x,w)=>x+ell[w],0);
    for(let w of B)if(ell[w]>0&&!elim){
     if(roots(k,E,m,U,a,b,c[w],t-ell[w],ell[w],false))elim=["Sroot",side,w,a,b,t,c[w],ell[w]];
     else if(roots(k,E,m,U,a,b,c[w],t-ell[w],ell[w],1))elim=["HSroot",side,w,a,b,t,c[w],ell[w]];
     else if(roots(k,E,m,U,a,b,c[w],t-ell[w],ell[w],2))elim=["Extroot",side,w,a,b,t,c[w],ell[w]];
    }
    for(let z of A)if(!elim){
     let leaf=T[z].filter(w=>is.has(w)&&col[w]!==side&&c[w]===1&&ell[w]>0);
     for(let mask=1;mask<(1<<leaf.length)&&!elim;mask++){
      const arr=leaf.filter((w,i)=>(mask>>i)&1).map(w=>ell[w]),t0=t-arr.reduce((u,v)=>u+v,0);
      if(arr.length>=2&&multiple(k,E,m,U,a,b,t0,arr))elim=["multi",side,z,a,b,t0,arr];
     }
    }
   }
   if(elim){out.killed.push([j,m,elim]);out.modes[elim[0]]=(out.modes[elim[0]]||0)+1;}
   else {out.after++;left.push(m);}
  }
  if(left.length){out.types++;out.rest.push([T,left]);}
 }
 return out;
};
const ans=filter(JSON.parse(require('node:fs').readFileSync(process.argv[2],"utf8")));
console.log(JSON.stringify({...ans,rest:undefined}));
