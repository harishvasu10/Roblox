import { createRequire } from 'node:module';
const { chromium } = createRequire('/home/user/roblox/pipeline/package.json')('playwright');
import { createServer } from 'node:http';
import { readFile, writeFile } from 'node:fs/promises';
import { extname, join } from 'node:path';
const root='/home/user/roblox/pipeline';
const [pageName, scale, outDir, spec, extra] = process.argv.slice(2);
const types={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.glb':'model/gltf-binary','.png':'image/png','.json':'application/json','.jpg':'image/jpeg'};
const server=createServer(async(req,res)=>{try{const p=join(root,decodeURIComponent(req.url.split('?')[0]));res.writeHead(200,{'Content-Type':types[extname(p)]||'application/octet-stream'});res.end(await readFile(p));}catch{res.writeHead(404);res.end();}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const s=+scale; const L=(extra||'').includes('land=1'); const pg=await b.newPage({viewport:{width:Math.round((L?1920:1080)*s),height:Math.round((L?1080:1920)*s)}});
pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto(`http://127.0.0.1:${server.address().port}/${pageName}?headless=1&scale=${s}${extra?'&'+extra:''}`);
await pg.waitForFunction(()=>window.READY===true,null,{timeout:180000});
const cuts=await pg.evaluate(()=>window.CUTS);
// spec: beat:frac,beat:frac  (beat 1-based; frac across the whole beat) or f123 = raw frame
const items=spec.split(',');
for(const w of [0,1]) await pg.evaluate(f=>window.captureFrame(f),w);
for(const it of items){
  let f;
  if(it.startsWith('f')) f=+it.slice(1); else { const [bt,fr]=it.split(':').map(Number); const cs=cuts.filter(c=>c[2]===bt); const a=cs[0][0], z=cs[cs.length-1][1]; f=Math.round((a+(z-a)*fr)*30); }
  const d=await pg.evaluate(f=>window.captureFrame(f),f);
  await writeFile(`${outDir}/${it.replace(':','_')}_f${f}.png`,Buffer.from(d.split(',')[1],'base64'));
  console.log('ok',it,f);
}
await b.close(); server.close();
