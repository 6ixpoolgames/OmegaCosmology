// Upper tail of sum c_j Gamma(m_j,1) using shifted Fourier inversion.
// Only small tails are needed for decisions. For nonnegative mean return
// 1 (conservative), or complement the reflected probability in test mode.
const pi=Math.PI;
const nodes=[.1252334085114689,.3678314989981802,.5873179542866175,.7699026741943047,.9041172563704749,.9815606342467192];
const weights=[.2491470458134028,.2334925365383548,.2031674267230659,.1600783285433462,.1069393259953184,.04717533638651183];
export function tail(cs,ns,cut=0,factor=1.4){
 let mu=0,top=-Infinity,v=0;
 for(let i=0;i<cs.length;i++){
  mu+=cs[i]*ns[i]; top=Math.max(top,cs[i]);v+=cs[i]*cs[i]*ns[i];
 }
 if(top<=0)return v===0?1:0;
 if(mu>0)return cut>0?1:1-tail(cs.map(x=>-x),ns,0,factor);
 // For a very small shift the contour is unnecessarily close to the pole.
 // A positive shift smaller than the nearest singularity is sufficient.
 let a=0,b=1/top;
 for(let j=0;j<48;j++){
  let s=(a+b)/2,m=0;
  for(let i=0;i<cs.length;i++)m+=ns[i]*cs[i]/(1-s*cs[i]);
  if(m>0)b=s;else a=s;
 }
 const s=Math.max((a+b)/2,.1/Math.sqrt(v));
 let lm=0,sigma2=0;
 const u=new Float64Array(cs.length);
 for(let i=0;i<cs.length;i++){
  lm-=ns[i]*Math.log1p(-s*cs[i]);
  u[i]=cs[i]/(1-s*cs[i]);sigma2+=ns[i]*u[i]*u[i];
 }
 const mgf=Math.exp(lm);
 // Markov bound already sufficient for this rejection.
 if(cut && mgf<cut*.99)return mgf;
 function f(t){
  let phase=0,amp=0;
  for(let j=0;j<u.length;j++){
   const q=t*u[j];
   phase+=ns[j]*Math.atan(q);amp+=ns[j]*Math.log1p(q*q);
  }
  return Math.exp(-.5*amp)*(s*Math.cos(phase)+t*Math.sin(phase))/(s*s+t*t);
 }
 let integral=0,left=0,right=Math.min(s,1/Math.sqrt(sigma2));
 for(let j=0;j<260;j++){
  const m=(left+right)/2,h=(right-left)/2;
  for(let i=0;i<6;i++)integral+=h*weights[i]*(f(m-h*nodes[i])+f(m+h*nodes[i]));
  // In log frequency, the log envelope is concave, 1/|s+it| <= 1/t.
  let loss=0,slope=0;
  for(let i=0;i<u.length;i++){
   const w=(u[i]*right)**2;
   loss+=.5*ns[i]*Math.log1p(w);slope+=ns[i]*w/(1+w);
  }
  if(Math.exp(-loss)<1e-13*slope){
   const p=mgf*integral/pi;
   if(!Number.isFinite(p)||p< -1e-10||p>1+1e-10)throw Error('inversion error '+p);
   return Math.max(0,Math.min(1,p));
  }
  left=right;right*=factor;
 }
 throw Error('tail integration failed');
}
// Test one fixed policy at one threshold, adding the mandatory zero observation
// in the nonnegative-mean representation. sign=+1 clearance, -1 harm.
export function rejects(hist,delta,sign,alpha,factor=1.4){
 const cs=[1-sign*delta],ns=[1];
 for(const [d,n] of hist){cs.push(sign*(d-delta));ns.push(n)}
 const p=tail(cs,ns,alpha,factor);
 if(Math.abs(p-alpha)<1e-8){
  const q=tail(cs,ns,0,1.25);
  if(Math.abs(q-p)>1e-9)throw Error('near cutoff inversion disagreement');
  return q<alpha-1e-10;
 }
 return p<alpha;
}
