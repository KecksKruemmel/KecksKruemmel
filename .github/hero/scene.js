import * as T from './node_modules/three/build/three.module.js';
const q=new URLSearchParams(location.search),W=+q.get('w')||1200,H=+q.get('h')||440,NIGHT=q.get('night')==='1',MOB=q.get('mob')==='1';
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;document.body.append(r.domElement);
let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
const h2=(x,z)=>{let n=Math.sin(x*127.1+z*311.7)*43758.5453;return n-Math.floor(n)};
const sm=x=>x*x*(3-2*x),noise=(x,z)=>{const a=Math.floor(x),b=Math.floor(z),u=sm(x-a),v=sm(z-b);return (h2(a,b)*(1-u)+h2(a+1,b)*u)*(1-v)+(h2(a,b+1)*(1-u)+h2(a+1,b+1)*u)*v};
const ss=(a,b,x)=>sm(Math.min(1,Math.max(0,(x-a)/(b-a)))),C=x=>new T.Color(x),mix=(a,b,k)=>C(a).lerp(C(b),k);
// Pixeltextur, selbst erzeugt
function tex(n,lo){const c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d');for(let y=0;y<n;y++)for(let x=0;x<n;x++){const v=Math.round(255*(lo+(1-lo)*rnd()));g.fillStyle=`rgb(${v},${v},${v})`;g.fillRect(x,y,1,1)}const t=new T.CanvasTexture(c);t.magFilter=T.NearestFilter;t.colorSpace=T.SRGBColorSpace;return t}
const scene=new T.Scene(),box=new T.BoxGeometry(1,1,1),ptx=tex(4,.84);
const M4=new T.Matrix4();
function inst(list,opt={}){const m=new T.InstancedMesh(box,new T.MeshLambertMaterial({map:ptx,...opt}),list.length);list.forEach((b,i)=>{M4.makeScale(b[4]||1,b[5]||1,b[6]||1).setPosition(b[0],b[1],b[2]);m.setMatrixAt(i,M4);m.setColorAt(i,b[3])});m.castShadow=m.receiveShadow=true;m.frustumCulled=false;return m}
// Gelaende
const water=x=>x, ground=[];const hgt=(x,z)=>{
  if(z>-9){const base=noise(x*.09+5,z*.12)*2.4-1+(z>4?-(z-4)*.12:0);const flat=Math.abs(x)<(NIGHT?56:46)&&z>-6&&z<4?0:1;return Math.round(base*flat)}
  const d=(-z-9);return Math.round(noise(x*.09+5,z*.12)*2.4-1+Math.pow(noise(x*.055+20,z*.07+9),1.7)*Math.min(26,d*.85))};
const river=(x,z)=>Math.abs(z-9-3*Math.sin(x*.07+1))<2.3;
for(let x=-85;x<=85;x++)for(let z=-52;z<=24;z++){let y=hgt(x,z),c;const n=h2(x*3,z*5);
  if(river(x,z)){ground.push([x,-2,z,mix('#2c6f8f','#3f8fae',n)]);continue}
  const near=river(x,z+1)||river(x,z-1);if(near)y=Math.min(y,-1);
  c=near?mix('#d9b873','#c8a45f',n):y>12?mix('#eef1f6','#d5dcea',n):y>7?mix('#6f6a72','#837c80',n):mix('#5c8a34','#7aa83d',n);
  ground.push([x,y-3,z,c,1,6,1]);
}
scene.add(inst(ground));
// Baeume
const trees=[];const tree=(x,z,s)=>{const y=hgt(x,z);const h=3+Math.floor(s*3);for(let i=0;i<h;i++)trees.push([x,y+.5+i,z,C('#5b3d22')]);
 for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let k=0;k<4;k++){const R=k<2?2:1;if(Math.abs(a)>R||Math.abs(b)>R||(Math.abs(a)==R&&Math.abs(b)==R&&h2(a+x,b+z+k)>.45))continue;trees.push([x+a,y+h-.5+k,z+b,mix(s>.72?'#c9751f':'#3f6f2a',s>.72?'#e59a2c':'#558a34',h2(a*7+x,b*3+k))])}};
[[-37,-4],[-43,3],[-49,-7],[-35,-13],[47,-9],[53,-13],[55,2],[-57,2],[-22,-17],[-6,-20],[12,-18],[25,-15],[-46,-16],[62,-7],[-64,-9],[33,-20],[-30,-24]].forEach(([x,z],i)=>tree(x,z,h2(i,3)));
scene.add(inst(trees));
// Haus: der Server steht hier und das Licht ist an
const house=[],hx=NIGHT?49:39,hz=1,hy=Math.max(hgt(hx,hz),0);for(let x=-3;x<=3;x++)for(let z=-3;z<=3;z++)for(let y=0;y<4;y++){if(Math.abs(x)<3&&Math.abs(z)<3)continue;if(z==3&&(Math.abs(x)==1||x==0&&0)&&y>0&&y<3)continue;house.push([hx+x,hy+.5+y,hz+z,Math.abs(x)==3&&Math.abs(z)==3?C('#4d3520'):mix('#a87b48','#bb8c55',h2(x,y+z))])}
for(let k=0;k<5;k++)for(let x=-4+k;x<=4-k;x++)for(let z=-4;z<=4;z++)house.push([hx+x,hy+4.5+k,hz+z,mix('#6d3326','#84402e',h2(x,z))]);
for(let x=-3;x<=3;x++)for(let z=-9;z<=-9;z++);house.push(...[0,1,2,3].map(i=>[hx+2,hy+7+i,hz-2,C('#77706f')]));
scene.add(inst(house));
const win=new T.Mesh(new T.BoxGeometry(4,2.2,.4),new T.MeshBasicMaterial({color:'#ffc04d'}));win.position.set(hx,hy+2,hz+2.7);scene.add(win);const lamp=new T.PointLight('#ffab3d',0,26,1.4);lamp.position.set(hx,hy+3,hz+6);scene.add(lamp);
// Name aus der eigenen Schrift Kecks Pixel
const WORD=NIGHT?'Discord':'Kecks';const G={D:['####.','#...#','#...#','#...#','#...#','#...#','####.'],i:['#','.','#','#','#','#','#'],o:['.....','.....','.###.','#...#','#...#','#...#','.###.'],r:['....','....','#.##','##..','#...','#...','#...'],d:['....#','....#','.##.#','#..##','#...#','#...#','.####'],K:["#...#","#..#.","#.#..","##...","#.#..","#..#.","#...#"],e:[".....",".....",".###.","#...#","#####","#....",".####"],c:["....","....",".###","#...","#...","#...",".###"],k:["#...","#...","#..#","#.#.","##..","#.#.","#..#"],s:[".....",".....",".####","#....",".###.","....#","####."]};
const L=[],P=2,dep=3;let cx=NIGHT?-35:-27;for(const ch of WORD){const g=G[ch];g.forEach((row,ry)=>[...row].forEach((p,rx)=>{if(p!=='#')return;for(let a=0;a<P;a++)for(let b=0;b<P;b++)for(let d=0;d<dep;d++){const X=cx+rx*P+a,Y=(6-ry)*P+b,n=h2(X*5+d,Y*9);const chip=h2(X*3.3+d*11,Y*7.7)>.94;L.push([X+.5,Y+.5,d-1,chip?C('#7a4115'):mix('#f5a21a','#ffc557',n)])}}));cx+=(g[0].length+1)*P}
const name=inst(L,{emissive:'#ff9500',emissiveIntensity:NIGHT?.3:.1});scene.add(name);
// Himmel
const sky=document.createElement('canvas');sky.width=2;sky.height=128;const sg=sky.getContext('2d'),st=new T.CanvasTexture(sky);st.colorSpace=T.SRGBColorSpace;scene.background=st;
function paint(k){const day=NIGHT?['#070b1c','#101a3a','#27315c','#4b4672']:['#28538c','#5e8fb5','#f3b765','#ffd894'],sto=['#1f2735','#34404f','#5a6673','#8a8f84'];const g=sg.createLinearGradient(0,0,0,128);[0,.35,.66,.85].forEach((p,i)=>g.addColorStop(p,'#'+mix(day[i],sto[i],k).getHexString()));sg.fillStyle=g;sg.fillRect(0,0,2,128);st.needsUpdate=true;return mix(day[2],sto[2],k)}
// Keks als Sonne
const ck=document.createElement('canvas');ck.width=ck.height=18;{const g=ck.getContext('2d');for(let y=0;y<18;y++)for(let x=0;x<18;x++){const d=Math.hypot(x-8.5,y-8.5);if(d>8.7||Math.hypot(x-16,y-2.5)<3.6)continue;const chip=[[5,5],[11,7],[7,11],[12,12],[4,9],[9,3],[9,15]].some(([a,b])=>(x==a||x==a+1)&&(y==b||y==b+1));g.fillStyle=chip?'#5a2f14':d>7.4?'#c67d2c':h2(x,y)>.6?'#ffd07a':'#f7b850';g.fillRect(x,y,1,1)}}
const ct=new T.CanvasTexture(ck);ct.magFilter=T.NearestFilter;ct.colorSpace=T.SRGBColorSpace;const sun=new T.Mesh(new T.PlaneGeometry(NIGHT?15:19,NIGHT?15:19),new T.MeshBasicMaterial({map:ct,transparent:true,fog:false}));sun.position.set(MOB?-22:NIGHT?-50:-31,MOB?39:NIGHT?24:27,-75);scene.add(sun);
if(NIGHT){const s=[];for(let i=0;i<150;i++)s.push([(rnd()-.5)*220,12+rnd()*55,-84,C('#fff'),.35+rnd()*.35,.35+rnd()*.35,.1]);const m=inst(s);m.material=new T.MeshBasicMaterial({color:'#dfe6ff',fog:false});m.castShadow=false;scene.add(m)}
// Wolken
function cloud(n,col,spread,y,zr){const l=[];for(let i=0;i<n;i++){const x=(rnd()-.5)*spread,z=zr[0]+rnd()*(zr[1]-zr[0]),w=5+rnd()*9;for(let k=0;k<4;k++)l.push([x+(rnd()-.5)*w,y+rnd()*2.4,z+(rnd()-.5)*5,mix(col[0],col[1],rnd()),3+rnd()*w,1.5+rnd()*2,3+rnd()*4])}const m=inst(l);m.castShadow=false;return m}
const fair=cloud(9,NIGHT?['#3b4468','#4a5378']:['#fff3dc','#ffffff'],190,29,[-55,-34]),fair2=fair.clone();scene.add(fair,fair2);
const front=cloud(150,['#2b313c','#474f5b'],190,25,[-48,-6]);scene.add(front);
// Regen
const RN=1500,rain=new T.InstancedMesh(new T.BoxGeometry(.07,1.7,.07),new T.MeshBasicMaterial({color:'#b9d4ea',transparent:true,opacity:.5}),RN);rain.frustumCulled=false;const rp=[...Array(RN)].map(()=>[(rnd()-.5)*130,rnd()*34,-26+rnd()*44,8+Math.floor(rnd()*4)]);scene.add(rain);
// Tornado
const TN=1500,tor=new T.InstancedMesh(box,new T.MeshLambertMaterial({map:ptx}),TN);tor.frustumCulled=false;const tp=[...Array(TN)].map((_,i)=>{const deb=i>TN*.86,u=deb?rnd()*.35:Math.pow(rnd(),.8);return{u,a:rnd()*6.283,k:deb?3+rnd()*7:rnd()*1.1,s:deb?.5+rnd()*.7:.8+u*1.5,v:deb?3:5+Math.round((1-u)*3),deb}});tp.forEach((p,i)=>tor.setColorAt(i,p.deb?mix(['#7aa83d','#6b4a2a','#f5a21a'][i%3],'#5b3d22',rnd()*.4):mix('#59606b','#8d929a',rnd())));scene.add(tor);
// Blitz
const bolt=new T.Group();scene.add(bolt);function mkBolt(x,z,s){const l=[];sd=s;let X=x;for(let y=27;y>1;y-=1){X+=Math.round((rnd()-.5)*3);l.push([X,y,z,C('#fff'),1,1.1,.6]);if(rnd()>.8)for(let k=1;k<5;k++)l.push([X+k*(rnd()>.5?1:-1),y-k,z,C('#fff'),.6,1,.5])}const m=inst(l);m.material=new T.MeshBasicMaterial({color:'#fff6d8',fog:false});m.castShadow=false;return m}
const b1=mkBolt(-36,-14,99),b2=mkBolt(30,-18,421);bolt.add(b1,b2);
// Licht
const hemi=new T.HemisphereLight('#fff','#6b5a3a',1),dir=new T.DirectionalLight('#ffd9a0',2.6);dir.position.set(-32,38,34);dir.castShadow=true;dir.shadow.mapSize.set(2048,2048);Object.assign(dir.shadow.camera,{left:-75,right:75,top:45,bottom:-45,near:1,far:150});dir.shadow.bias=-.0008;dir.shadow.normalBias=.04;scene.add(hemi,dir);
scene.fog=new T.Fog('#fff',62,150);
const cam=new T.PerspectiveCamera(MOB?34:27,W/H,1,300),o=new T.Object3D(),TAU=6.283185;
const fp=[...Array(70)].map(()=>[(rnd()-.5)*110,1+rnd()*9,-8+rnd()*22,rnd()*6.28,1+Math.floor(rnd()*3)]),flies=new T.InstancedMesh(box,new T.MeshBasicMaterial({color:'#ffd75e',fog:false}),70);flies.frustumCulled=false;scene.add(flies);
window.draw=t=>{const k=NIGHT?0:ss(.16,.32,t)*(1-ss(.76,.92,t));
 const f=paint(k);let fl=0;for(const [a,b] of [[.405,b1],[.585,b2]]){const d=t-a;const on=!NIGHT&&d>=0&&d<.034;b.visible=on&&(d<.012||d>.018);if(b.visible)fl=1;else if(on)fl=.35}
 scene.fog.color.copy(f);if(fl){scene.background=C('#8f9db3').lerp(C('#3a4350'),1-fl*.8)}else scene.background=st;
 hemi.color.copy(NIGHT?C('#7f92d8'):mix('#ffe9c4','#9fb0c4',k));hemi.intensity=(NIGHT?.75:1.25-k*.25)+fl*2;dir.intensity=NIGHT?.75:2.7-k*1.7+fl*1.5;dir.color.copy(NIGHT?C('#9db4ff'):mix('#ffd49a','#a9bacd',k));
 lamp.intensity=NIGHT?160:k*110;win.material.color.copy(mix('#8b6a3c','#ffc75c',NIGHT?1:.35+k*.65));
 sun.material.opacity=1-k;name.material.emissiveIntensity=NIGHT?.3:.1+k*.17;
 fair.position.x=((t*190+95)%190)-95;fair2.position.x=fair.position.x+(fair.position.x>0?-190:190);fair.visible=fair2.visible=k<.98;
 front.visible=!NIGHT;front.position.x=170*(1-ss(.08,.36,t))-190*ss(.7,.98,t);
 rain.visible=k>.02;rain.material.opacity=.5*k;if(k>.02)rp.forEach((p,i)=>{let y=(((p[1]-t*p[3]*34*1.5)%34)+34)%34;o.position.set(p[0]-(34-y)*.22,y,p[2]);o.rotation.set(0,0,-.21);o.scale.setScalar(1);o.updateMatrix();rain.setMatrixAt(i,o.matrix)});rain.instanceMatrix.needsUpdate=true;
 const tx=78-156*ss(.2,.86,t)*1-0,ts=ss(.2,.3,t)*(1-ss(.78,.86,t));tor.visible=!NIGHT&&ts>.01;
 if(tor.visible){tp.forEach((p,i)=>{const R=(p.deb?p.k:1+Math.pow(p.u,1.7)*9+p.k),a=p.a+t*TAU*p.v*3,y=p.u*27*ts,sw=Math.sin(p.u*4+t*TAU*3)*2.2*p.u;o.position.set(tx+sw+Math.cos(a)*R,y,-13+Math.sin(a)*R*.7);o.rotation.set(a,a*1.3,0);o.scale.setScalar(p.s*ts);o.updateMatrix();tor.setMatrixAt(i,o.matrix)});tor.instanceMatrix.needsUpdate=true}
 flies.visible=NIGHT;if(NIGHT){fp.forEach((p,i)=>{o.position.set(p[0]+Math.sin(t*TAU+p[3])*2,p[1]+Math.sin(t*TAU*2+p[3])*.8,p[2]);o.rotation.set(0,0,0);o.scale.setScalar(.12+.3*Math.max(0,Math.sin(t*TAU*p[4]+p[3])));o.updateMatrix();flies.setMatrixAt(i,o.matrix)});flies.instanceMatrix.needsUpdate=true;lamp.intensity=160+18*Math.sin(t*TAU*3)}
 const s=Math.sin(t*TAU),c=Math.cos(t*TAU);if(MOB){cam.position.set(4*s,15+c*.6,74);cam.lookAt(0,14,-4)}else{NIGHT?(cam.position.set(4*s,13+c*.5,78),cam.lookAt(0,NIGHT?10:0,-4)):(cam.position.set(6*s,14.5+c*.8,64),cam.lookAt(2.5,10.2,-4))}
 r.render(scene,cam)};
window.ready=1;
