/* Potret satu bagian: node uji-potret.mjs src/jetson.js buatJetson /tmp/a.png [azimut] [elevasi] [zoom] */
import { createRequire } from 'module'; import path from 'path'; import { fileURLToPath } from 'url';
const req = createRequire('/tmp/3d/n/'), es = req('esbuild'), { chromium } = createRequire(process.env.NODE_PATH + '/')('playwright');
const [, , file, fn, out, az = 30, el = 40, zoom = 1] = process.argv, D = path.dirname(fileURLToPath(import.meta.url));
const src = `import * as T from 'three';import{RoomEnvironment}from'three/addons/environments/RoomEnvironment.js';import{${fn} as f}from'${path.resolve(file)}';
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(1200,850);document.body.append(r.domElement);r.shadowMap.enabled=true;r.toneMapping=T.AgXToneMapping;r.toneMappingExposure=1.25;
const s=new T.Scene();s.background=new T.Color('#5d7387');s.environment=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;s.environmentIntensity=.6;
const o=f();s.add(o);const b=new T.Box3().setFromObject(o),c=b.getCenter(new T.Vector3()),z=b.getSize(new T.Vector3()),R=z.length()/2;
const l=new T.DirectionalLight('#fff4e6',2.6);l.position.set(c.x-R*1.2,c.y+R*2.4,c.z+R);l.target.position.copy(c);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-R,right:R,top:R,bottom:-R,near:.1,far:R*6});l.shadow.normalBias=.15;s.add(l,l.target);
const p=new T.Mesh(new T.PlaneGeometry(R*12,R*12).rotateX(-Math.PI/2),new T.MeshStandardMaterial({color:'#6b8296',roughness:.9}));p.position.y=b.min.y-.01;p.receiveShadow=true;s.add(p);
const cam=new T.PerspectiveCamera(28,1200/850,1,R*20),A=${az}*Math.PI/180,E=${el}*Math.PI/180,d=R/Math.sin(14*Math.PI/180)/${zoom}*.95;cam.position.set(c.x+d*Math.cos(E)*Math.sin(A),c.y+d*Math.sin(E),c.z+d*Math.cos(E)*Math.cos(A));cam.lookAt(c);r.render(s,cam);
console.log('segitiga',r.info.render.triangles,'draw call',r.info.render.calls,'ukuran',z.toArray().map(v=>v.toFixed(1)).join(' x '),'min',b.min.toArray().map(v=>v.toFixed(1)).join(', '));window.siap=1`;
const js = (await es.build({ stdin: { contents: src, resolveDir: D, loader: 'js' }, bundle: true, write: false, format: 'iife', nodePaths: ['/tmp/3d/n/node_modules'] })).outputFiles[0].text;
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), g = await b.newPage({ viewport: { width: 1200, height: 850 } });
g.on('console', m => console.log(m.text())); g.on('pageerror', e => console.log('ERROR', e.message));
await g.setContent('<body style="margin:0"></body>'); await g.addScriptTag({ content: js }); await g.waitForFunction('window.siap', null, { timeout: 60000 }).catch(() => { }); await g.screenshot({ path: out }); await b.close();
