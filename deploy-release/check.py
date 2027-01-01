import requests,hashlib,json,concurrent.futures as cf,sys,time,subprocess as sp
from pathlib import Path
idx={k:v for file in Path('../release-site/lookup').glob('*.json') for k,v in json.loads(file.read_bytes()).items()}
expected={l.split('\t')[1]:l.split()[2] for l in sp.check_output(['git','ls-tree','-r','f0013858']).decode().splitlines() if '/' in l}
sample={}
for name,(n,o,l,s) in idx.items():
 if n>int(sys.argv[2]):continue
 key=(n,name.split('/')[0],name.split('.')[-1])
 if key not in sample or l<idx[sample[key]][2]:sample[key]=name
def check(name):
 for i in range(3):
  try:
   r=requests.get(sys.argv[1]+'/'+name,timeout=45)
   b=r.content
   if r.status_code==200 and r.headers.get('X-Forma-Source') and hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==expected[name]:return True
   reason=(r.status_code,len(b),r.headers.get('X-Forma-Source'),str(b[:30]))
  except Exception as e:reason=str(e)[:90]
  time.sleep(2)
 print('FAIL',name,reason,flush=True)
 return False
with cf.ThreadPoolExecutor(5) as pool:
 a=list(pool.map(check,sample.values()))
print('OK',sum(a),'/',len(a))
assert all(a)
