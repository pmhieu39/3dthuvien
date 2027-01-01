from pathlib import Path
import json,shutil,re,hashlib,sys,urllib.request
root=Path(__file__).resolve().parent
url='https://github.com/pmhieu39/3dthuvien/releases/download/forma-assets-f0013858/index.json'
out=root.parent.parent/'release-site'
out.mkdir(exist_ok=True)
(out/'lookup').mkdir(exist_ok=True)
raw=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urllib.request.urlopen(url,timeout=90).read()
if hashlib.sha256(raw).hexdigest()!='b54b3361f00f55798dcc712f2dc9eba1de26f9febcf07a751319e97f206feb20':raise ValueError('Unexpected release manifest')
index=json.loads(raw)
maps=[{} for _ in range(128)]
for name,x in index.items():
 h=0
 for c in name:h=(h*31+ord(c))%128
 maps[h][name]=x
for i,m in enumerate(maps):(out/'lookup'/f'{i}.json').write_text(json.dumps(m,separators=(',',':')))
dirs=['ABO','BeMat','Cay','DoThi','Hinh','KienTruc','MayBay','MoPhong','MoRong','WeedsJS','Embedded']
(out/'_routes.json').write_text(json.dumps(dict(version=1,include=['/'+d+'/*' for d in dirs],exclude=[])))
shutil.copyfile(root/'release-worker.js',out/'_worker.js')
shutil.copyfile(root/'_headers',out/'_headers')
src='forma-2e4a8865bfdd.js'
s=(root.parent/src).read_text(encoding='utf8')
for folder in ('DoThi','KienTruc'):s=s.replace('https://3dthuvien-'+folder.lower()+'.pages.dev','/'+folder)
s,c=re.subn('GZ="[a-zA-Z0-9+/=]{100000,}"','GZ="/Embedded/polyplant.js"',s)
assert c==1
s=s.replace('Wm||(Wm=URL.createObjectURL(new Blob([Yf(GZ)],{type:"text/javascript"})))','Wm||(Wm=GZ)')
assert 'Yf(GZ)' not in s
s,c=re.subn(r'Uint8Array.from\(atob\("Z2xU[A-Za-z0-9+/=]{100000,}"\),c=>c.charCodeAt\(0\)\)','new Uint8Array(await (await fetch("/Embedded/B07B8JXP8G.glb",{signal:e})).arrayBuffer())',s)
assert c==1
new='forma-release-'+hashlib.sha256(s.encode()).hexdigest()[:12]+'.js'
(out/new).write_text(s,encoding='utf8')
(out/'index.html').write_text((root.parent/'index.html').read_text(encoding='utf8').replace(src,new),encoding='utf8')
print(len(index),new)
