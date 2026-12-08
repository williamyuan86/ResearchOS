"""Read-only file-pin and stage-arithmetic checks, not scientific certification."""
import argparse,hashlib,json,math,re,sys
from pathlib import Path

def nonnegative_number(x):
 try:return type(x) in (int,float) and math.isfinite(x) and x>=0
 except OverflowError:return False

def check_pins(rows,root):
 root=root.resolve(strict=True);seen=set()
 if not isinstance(rows,list) or not rows:raise ValueError('pins must be a nonempty list')
 for r in rows:
  raw=r['path'];p=Path(raw)
  if p.is_absolute() or '..' in p.parts or p.as_posix()!=raw:raise ValueError('pin path must be normalized relative path')
  if raw in seen:raise ValueError('duplicate pin path')
  seen.add(raw);target=(root/p).resolve(strict=True)
  if not target.is_relative_to(root):raise ValueError('pin target escapes declared root')
  digest=r['sha256']
  if not isinstance(digest,str) or not re.fullmatch('[0-9a-f]{64}',digest):raise ValueError('invalid SHA-256')
  h=hashlib.sha256()
  with target.open('rb') as f:
   for block in iter(lambda:f.read(1048576),b''):h.update(block)
  if h.hexdigest()!=digest:raise ValueError('pin mismatch: '+raw)
 return len(rows)

def check_trace(rows,atol):
 if not isinstance(rows,list) or not rows:raise ValueError('trace must be a nonempty list')
 if not nonnegative_number(atol):raise ValueError('atol must be finite and nonnegative')
 seen=set()
 for r in rows:
  rid=r['id']
  if not isinstance(rid,str) or not rid or rid in seen:raise ValueError('invalid/duplicate record identity')
  seen.add(rid)
  for prefix in ['fn','fp']:
   field=prefix+'_components';total='total_'+prefix
   if prefix=='fp' and field not in r and total not in r:continue
   parts=r[field];n=r[total]
   if not isinstance(parts,dict) or not parts or any(type(v) is not int or v<0 for v in parts.values()) or type(n) is not int or n<0:raise ValueError('counts require nonnegative integers')
   if sum(parts.values())!=n:raise ValueError('count partition mismatch: '+rid)
  times=r['stage_seconds'];total=r['fit_seconds']
  if r['mutually_exclusive'] is not True:raise ValueError('exclusive time regions are not declared')
  if not isinstance(times,dict) or not times or not all(nonnegative_number(t) for t in times.values()) or not nonnegative_number(total):raise ValueError('timing must be finite and nonnegative')
  if abs(sum(times.values())-total)>atol:raise ValueError('stage time sum mismatch: '+rid)
 return len(rows)

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('kind',choices=['pins','trace']);p.add_argument('input',type=Path);p.add_argument('--root',type=Path);p.add_argument('--atol',type=float,default=1e-6);args=p.parse_args()
 try:
  data=json.loads(args.input.read_text())
  if args.kind=='pins' and args.root is None:raise ValueError('--root is required for pins')
  count=check_pins(data,args.root) if args.kind=='pins' else check_trace(data,args.atol)
  result={'status':'PASS','check':args.kind,'records':count,'scope':'Declared byte identity or arithmetic only; does not certify metric semantics, disjointness, sampling assumptions or scientific claims.','writes':0,'model_fits':0};code=0
 except (ValueError,KeyError,TypeError,OSError) as e:
  result={'status':'FAIL','check':args.kind,'error':str(e),'writes':0,'model_fits':0};code=1
 print(json.dumps(result,ensure_ascii=False));return code
if __name__=='__main__':sys.exit(main())
