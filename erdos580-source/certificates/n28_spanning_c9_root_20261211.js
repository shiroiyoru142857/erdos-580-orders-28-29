
function scan(p,missing){
 const n=10, full=(1<<n)-1, deg=[], rem=[], adj=Array(n).fill(0);
 let sequences=0,graphs=0,exceptions=[];
 function has(A,u,v){
  const failed=new Uint8Array(n*(1<<n));
  function go(x,M,l){
   if(l===p-1)return !!(A[x]>>v&1);
   const code=x*(1<<n)+M;
   if(failed[code])return false;
   for(let S=A[x]&~M&~(1<<v);S;S&=S-1){let bit=S&-S,y=31-Math.clz32(bit);if(go(y,M|bit,l+1))return true;}
   failed[code]=1;return false;
  }
  return go(u,1<<u,1);
 }
 function biconn(A,u,v){
   const B=A.slice();B[u]|=1<<v;B[v]|=1<<u;
   for(let i=0;i<n;i++){const allow=full^(1<<i);let seen=0,todo=allow&-allow;
    while(todo){const b=todo&-todo;todo^=b;if(b&seen)continue;seen|=b;const j=31-Math.clz32(b);todo|=B[j]&allow&~seen;}
    if(seen!==allow)return false;
   }return true;
 }
 function check(){
   graphs++;
   const A=adj.map((a,i)=>full^a^(1<<i));
   for(let u=0;u<n;u++)for(let v=u+1;v<n;v++){
    if(!has(A,u,v)&&biconn(A,u,v)){exceptions.push({deg:deg.slice(),adj:adj.slice(),uv:[u,v]});if(exceptions.length>=40)return true;}
   }
 }
 function mat(i){
  while(i<n&&!rem[i])i++;
  if(i===n)return check();
  let K=rem[i], av=[];
  for(let j=i+1;j<n;j++)if(rem[j]&&deg[i]+deg[j]>=p-2)av.push(j);
  if(av.length<K)return false;
  for(const j of av)if(rem[j]>(n-i-1))return false;
  function pick(t,k){
    if(!k){rem[i]=0;const stop=mat(i+1);rem[i]=K;return stop;}
    for(let a=t;a<=av.length-k;a++){
      const j=av[a];rem[j]--;adj[i]^=1<<j;adj[j]^=1<<i;
      const stop=pick(a+1,k-1);
      adj[i]^=1<<j;adj[j]^=1<<i;rem[j]++;
      if(stop)return true;
    }
    return false;
  }
  return pick(0,K);
 }
 function seq(i,lim,t){
   if(i===n){if(t%2)return false;sequences++;
     for(let j=0;j<n;j++)if(deg.filter((d,k)=>k!==j&&d>0&&d+deg[j]>=p-2).length<deg[j])return false;
     for(let j=0;j<n;j++)rem[j]=deg[j];
     return mat(0);
   }
   for(let d=0;d<=Math.min(lim,2*missing-t);d++){deg[i]=d;if(seq(i+1,d,t+d))return true;}
   return false;
 }
 const early=seq(0,n-1,0);return {p,missing,sequences,graphs,early,exceptions};
}
for(const [p,m,c] of [[8,10,412],[9,8,4]]){const R=scan(p,m);if(R.early||R.exceptions.length||R.graphs!==c)throw Error("failure");console.log(p,m,R.sequences,R.graphs,R.exceptions.length);}