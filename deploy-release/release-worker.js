const origin='https://github.com/pmhieu39/3dthuvien/releases/download/forma-assets-f0013858/'
const types={js:'application/javascript; charset=utf-8',html:'text/html; charset=utf-8',txt:'text/plain; charset=utf-8',png:'image/png',jpg:'image/jpeg',jpeg:'image/jpeg',webp:'image/webp',bin:'application/octet-stream',glb:'model/gltf-binary'}
const special={'Embedded/polyplant.js':['polyplant.js.gz',0,3709897,7037751],'Embedded/B07B8JXP8G.glb':['B07B8JXP8G.glb',0,80872,80872]}
export default {
 async fetch(req,env,ctx){
  const u=new URL(req.url)
  if(!/^\/(ABO|BeMat|Cay|DoThi|Hinh|KienTruc|MayBay|MoPhong|MoRong|WeedsJS|Embedded)\//.test(u.pathname))return env.ASSETS.fetch(req)
  if(!['GET','HEAD'].includes(req.method))return new Response(null,{status:405})
  let path
  try{path=decodeURIComponent(u.pathname.slice(1))}catch{return new Response(null,{status:400})}
  const key=new Request(u.origin+u.pathname+'?release=f0013858-2')
  const cache=caches.default
  const reply=r=>req.method==='HEAD'?new Response(null,{headers:r.headers,status:r.status}):r
  const hit=await cache.match(key).catch(()=>null)
  if(hit)return reply(hit)
  let entry=special[path]
  if(!entry){
   let h=0
   for(const c of path)h=(h*31+c.charCodeAt(0))%128
   const map=await env.ASSETS.fetch(new URL('/lookup/'+h+'.json',u))
   if(!map.ok)return new Response(null,{status:502})
   entry=(await map.json())[path]
  }
  if(!entry)return new Response(null,{status:404})
  const [pack,start,len,size]=entry
  const name=typeof pack==='number'?String(pack).padStart(3,'0')+'.bin':pack
  const end=start+len-1
  const ext=path.split('.').pop()
  const zipped=['js','html','txt'].includes(ext)
  for(let i=0;i<3;i++){
   try{
    const r=await fetch(origin+name+'?forma=1'+(i?'&retry='+Date.now():''),{headers:{Range:'bytes='+start+'-'+end,'Accept-Encoding':'identity'},redirect:'follow',cache:'no-store'})
    const ok=(r.status===206&&r.headers.get('Content-Range')?.startsWith('bytes '+start+'-'+end+'/'))||(r.status===200&&start===0&&Number(r.headers.get('Content-Length'))===len)
    if(!ok){await r.body?.cancel();await new Promise(resolve=>setTimeout(resolve,250*(i+1)));continue}
    const headers={'Content-Type':types[ext],'Cache-Control':'public, max-age=86400, s-maxage=604800','X-Content-Type-Options':'nosniff','X-Forma-Source':'release-'+name,'Access-Control-Allow-Origin':'*'}
    if(zipped)headers['Content-Encoding']='gzip'
    const res=new Response(r.body,{headers,encodeBody:'manual'})
    if(size<16000000)ctx.waitUntil(cache.put(key,res.clone()).catch(()=>{}))
    return reply(res)
   }catch{}
  }
  return new Response('Không tải được dữ liệu GitHub',{status:502,headers:{'Cache-Control':'no-store'}})
 }
}
