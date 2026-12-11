function sets(k){let result=[];function rec(n,last,arr){if(n===0){if(arr.length>1)result.push(arr.slice());return}for(let i=1;i<=Math.min(n,last);i++)rec(n-i,i,[...arr,i])}rec(k,k,[]);return result}
function bound(s,p){const ch=x=>x*(x-1)/2;if(p===s)return ch(s);if(p===1)return 1/0*-1;if(p===2&&s>2)return -Infinity;const a0=2,a1=Math.floor((p+1)/2),fn=a=>ch(p+2-a)+a*(s-p-1+a)-s;return Math.max(fn(a0),fn(a1))}
function table(k,f,j){let best=-1,arr=[];for(const sizes of sets(k)){const walk=(i,ps,m)=>{if(i===sizes.length){if(m>=40)arr.push([m,sizes,ps]);return}const s=sizes[i];for(let p=1;p<=Math.min(s,f-1);p++){if(ps.some(q=>q+p>=f+j-1))continue;let e=bound(s,p);if(!Number.isFinite(e))continue;walk(i+1,[...ps,p],m+e)}};walk(0,[],0)}return {best,arr}}

console.log(JSON.stringify(table(14,10,4).arr));
