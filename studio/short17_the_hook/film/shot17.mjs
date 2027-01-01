// node shot17.mjs data.json OUTDIR WIDTH [part/of] -> one jpg for each picture
import {createRequire} from 'module'; const rq=createRequire('/tmp/wm/'); const {chromium}=rq('/tmp/wm/pw.cjs'); import http from 'http'; import fs from 'fs'
const [pi,pn]=(process.argv[5]||'0/1').split('/').map(Number); const data=JSON.parse(fs.readFileSync(process.argv[2])).filter((_,i)=>i%pn==pi), out=process.argv[3], W=+(process.argv[4]||270), H=Math.round(W*16/9); fs.mkdirSync(out,{recursive:true})
const M={'/nm/':'/tmp/wm/node_modules/','/tx/':'/tmp/f17/tx/','/sky/':'/tmp/wm/sky/'}, F='/mnt/project-files/short20/film/'
const sv=http.createServer((q,a)=>{let u=decodeURI(q.url.split('?')[0]),p=null;for(const k in M)if(u.startsWith(k))p=M[k]+u.slice(k.length);if(u=='/')p=F+'view17.html';if(u=='/clouds.json')p=F+'clouds.json';p??='/tmp/f17'+u;if(!fs.existsSync(p)){a.writeHead(404);return a.end()}a.writeHead(200,{'content-type':p.endsWith('js')?'text/javascript':p.endsWith('html')?'text/html':'application/octet-stream'});a.end(fs.readFileSync(p))}).listen(0)
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']}); const pg=await b.newPage({viewport:{width:W,height:H}}); pg.on('pageerror',e=>console.log('ERR',e.message)); pg.on('console',m=>{if(/NO MESH|rror/.test(m.text()))console.log(m.text())})
await pg.goto('http://localhost:'+sv.address().port); await pg.waitForFunction('window.ready',null,{timeout:60000})
for(const d of data){const u=await pg.evaluate(([d,w,h])=>{try{draw(d,w,h)}catch(e){return 'E'+e.stack}return document.getElementById('c').toDataURL('image/jpeg',.9)},[d,W,H]); if(u[0]=='E'){console.log(d.tag,u.slice(0,400));continue} fs.writeFileSync(`${out}/${d.tag}.jpg`,Buffer.from(u.split(',')[1],'base64'))}
await b.close(); sv.close()
