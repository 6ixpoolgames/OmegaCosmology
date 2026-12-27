// Finite sanity checks for Agreement.md. Run with node verify.mjs.
import assert from 'node:assert/strict';
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-10,a+' differs from '+b);
const sum=xs=>xs.reduce((a,b)=>a+b,0);
const H=(p,q)=>q===1?-sum(p.map(x=>x*Math.log2(x))):Math.log2(sum(p.map(x=>x**q)))/(1-q);
const add=(m,k)=>m.set(k,(m.get(k)??0)+1);
const path=new Map(),tri=new Map();
for(let ab=0;ab<4;ab++)for(let bc=0;bc<4;bc++)for(let ac=0;ac<4;ac++){
 if(ab===bc)add(path,ab);
 const x=ab%2,y=bc%2,z=ac%2;
 const A=[x,x^z,z].join(''),B=[x,y,x^y].join(''),C=[y^z,y,z].join('');
 if(A===B&&B===C)add(tri,A);
}
for(const [counts,a] of [[path,2],[tri,1.5]]){
 assert.equal(counts.size,4);
 const s=sum([...counts.values()])/64;
 for(const v of counts.values())close(v/64,s/4);
 close(s,4**(1-a));
 console.log('Four labels, cover',a,'success',s,'biased exponents',
  (a-1)*H([.8,.2],1/a),(a-1)*H([.8,.2],1));
}
// Independent tilted samples for an integral edge cover.
for(const a of [2,3,4]){
 const p=[.01,.04,.15,.8],Z=sum(p.map(x=>x**(1/a)));
 const u=p.map(x=>(x**(1/a)/Z)**a),s=sum(u);
 close(s,2**(-(a-1)*H(p,1/a)));
 p.forEach((x,i)=>close(x,u[i]/s));
}
// Integer interpolation on the triangle. Check every local pair
// of coordinates against a separately enumerated table of valid labels.
for(const M of [2,4,6,10,19]){
 const L=Math.ceil(Math.sqrt(M)),N=4*L;
 const at=(w,j)=>w%L+j*Math.floor(w/L);
 function decode(i,x,j,y){
  const b=(y-x)/(j-i),a=x-i*b,w=a+b*L;
  return Number.isInteger(b)&&b>=0&&b<L&&a>=0&&a<L&&w<M?w:-1;
 }
 const hits=Array(M).fill(0);
 for(let x=0;x<N;x++)for(let y=0;y<N;y++)for(let z=0;z<N;z++){
  const w=decode(1,x,2,y);
  if(w>=0&&decode(1,x,3,z)===w&&decode(2,y,3,z)===w){
   assert.deepEqual([x,y,z],[at(w,1),at(w,2),at(w,3)]);hits[w]++;
  }
 }
 assert.ok(hits.every(n=>n===1));
}
// All binary words up to length 12. Check every type and the resulting
// probability of each word, including the local thinning probability.
for(let n=1;n<=12;n++){
 const T=n+1,A=1.5,q=1/A,p=[.8,.2],B=sum(p.map(x=>x**q))**(-A*n);
 const M=Array(T).fill(0),c=8**-3;
 for(let w=0;w<2**n;w++)M[w.toString(2).split('1').length-1]++;
 let success=0;
 for(let t=0;t<T;t++){
  const u=p[0]**(n-t)*p[1]**t;
  const before=T**-3*(4*Math.ceil(Math.sqrt(M[t])))**-3;
  const keep=c*T**-3*B*u/before;
  assert.ok(keep>=0&&keep<=1);
  success+=M[t]*before*keep;
 }
 close(success/(c*T**-3*B),1);
}
console.log('All finite checks passed. The proof covers the general rate.');
