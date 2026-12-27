// Unseen outcomes must never be silently scored as failures.
// Each row has a pre-decision class z and a paired, signed score per plan.
// Positive differences mean harm from substitution. "No change" is implicit.
const defaultBets=[1, .7, .4, .2, .1, .05, .025, .0125, .00625];
function checked(rows) {
  const width=rows[0]?.diff?.length;
  if(!Number.isInteger(width)||width<1) throw Error('Empty plan or task set');
  const groups=new Map();
  for(const {z,diff} of rows) {
    if(typeof z!=='string'||!z||!Array.isArray(diff)||diff.length!==width)
      throw Error('Need a consistent plan set and a named class');
    for(const x of diff) if(!Number.isFinite(x)||Math.abs(x)>1) throw Error('Invalid score');
    if(!groups.has(z)) groups.set(z,[]);
    groups.get(z).push(diff);
  }
  return {width,groups};
}
export function point(rows) {
  const {width,groups}=checked(rows);
  let sum=0;
  const selected=[];
  for(const [z,values] of groups) {
    const totals=Array(width).fill(0);
    for(const v of values) for(let k=0;k<width;k++) totals[k]+=v[k];
    const best=Math.max(0,...totals);
    sum+=best;
    selected.push({z,index:best>0?totals.indexOf(best):-1,average:best/values.length});
  }
  return {loss:sum/rows.length,selected};
}

// For a given stake, the worst product factorizes across observable classes.
// Returns a lower bound on log evidence for the true population maximizer.
export function logFloor(rows,stakes=defaultBets) {
  const {width,groups}=checked(rows);
  if(!stakes.length||!stakes.every(t=>Number.isFinite(t)&&t>0&&t<=1)) throw Error('Invalid stakes');
  // Group repeated rows only as a computational shortcut. Each row must
  // correspond to an independently sampled task in the statistical design.
  const histograms=Array.from(groups.values(),values=>{
    const counts=new Map();
    for(const v of values) {
      const key=v.join(',');
      if(!counts.has(key)) counts.set(key,{v,n:0});
      counts.get(key).n++;
    }
    return {count:values.length,terms:[...counts.values()]};
  });
  return d=>{
    if(!(d>=0&&d<1)) throw Error('Threshold must be in [0,1)');
    const logs=stakes.map(t=>{
      let result=0;
      for(const {count,terms} of histograms) {
        // Compare with implicit zero action. Work in log space. When t=1
        // and x=1 a factor can vanish, as required by the test.
        const sums=Array(width).fill(0);
        const base=1-d+t*d;
        for(const {v,n} of terms) for(let k=0;k<width;k++)
          sums[k]+=n*Math.log1p(-t*v[k]/base);
        result+=Math.min(0,...sums)+count*Math.log1p(t*d/(1-d));
      }
      return result;
    });
    const m=Math.max(...logs);
    return m===-Infinity?m:m+Math.log(logs.reduce((s,x)=>s+Math.exp(x-m),0)/logs.length);
  };
}
export function upper(rows,alpha=.05,stakes=defaultBets) {
  if(!(alpha>0&&alpha<1)) throw Error('Confidence error must be in (0,1)');
  const floor=logFloor(rows,stakes), target=-Math.log(alpha);
  let lo=0,hi=1;
  for(let i=0;i<40;i++) {
    const d=(lo+hi)/2;
    if(floor(d)>=target) hi=d;
    else lo=d;
  }
  return hi;
}

// Evidence against a loss at or below d. IID tasks are required. Select a
// plan from earlier tasks in the same class BEFORE seeing this row's scores.
export function logHarm(rows,d,stakes=defaultBets) {
  const {width}=checked(rows);
  if(!(d>=0&&d<1)||!stakes.length||!stakes.every(t=>Number.isFinite(t)&&t>0&&t<=1)) throw Error('Invalid test');
  const past=new Map(),counts=new Map();
  for(const {z,diff} of rows) {
    if(!past.has(z)) past.set(z,Array(width).fill(0));
    const history=past.get(z);
    let j=-1;
    for(let k=0;k<width;k++) if(history[k]>(j<0?0:history[j])) j=k;
    const y=j<0?0:diff[j];
    counts.set(y,(counts.get(y)??0)+1);
    for(let k=0;k<width;k++) history[k]+=diff[k];
  }
  const logs=stakes.map(t=>{
    let sum=0;
    for(const [y,n] of counts) sum+=n*Math.log1p(t*(y-d)/(1+d));
    return sum;
  });
  const m=Math.max(...logs);
  return m===-Infinity?m:m+Math.log(logs.reduce((s,x)=>s+Math.exp(x-m),0)/logs.length);
}

// Independently generated attempts conditional on task and configuration.
// p[h] is the number of calls to configuration h, not a probability.
export function coverage(counts,p) {
  if(counts.length!==p.length) throw Error('Plan dimension mismatch');
  let miss=1;
  for(let h=0;h<p.length;h++){
    const {trials,hits}=counts[h], n=p[h];
    if(![trials,hits,n].every(Number.isSafeInteger)||hits<0||n<0||n>trials||hits>trials)
      throw Error('Invalid number of trials, hits or requests');
    for(let i=0;i<n;i++) miss*=Math.max(0,trials-hits-i)/(trials-i);
  }
  return 1-miss;
}
