const T=THREE
let engine,cam,scene,root,texEarth,prev=-1,spinFns=[],env
function material(color,metalness=.25,roughness=.32,tex=null){return new T.MeshPhongMaterial({color,map:tex,shininess:48,specular:metalness>.6?0xb6ab80:0x454859})}
function flat(c){return new T.MeshBasicMaterial({color:c})}
function mesh(parent,geo,mat,x,y,z){let m=new T.Mesh(geo,mat);m.position.set(x,y,z);parent.add(m);return m}
function cube(p,w,h,d,m,x=0,y=0,z=0,r=0){return mesh(p,r?new Round(w,h,d,2,r):new T.BoxGeometry(w,h,d),m,x,y,z)}
function mapTex(w,h,fn){
 let a=document.createElement('canvas');a.width=w;a.height=h;fn(a.getContext('2d'),w,h)
 let map=new T.CanvasTexture(a);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4;return map
}
const cobalt=0x1043ab,ice=0x9eb7d2,obs=0x091323,brass=0xebad41
function initScene(){
 if(!engine){
 engine=new T.WebGLRenderer({alpha:true,antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'})
 engine.setSize(856,856);engine.toneMapping=T.ACESFilmicToneMapping;engine.toneMappingExposure=1.08
 cam=new T.PerspectiveCamera(33,1,.08,100);cam.position.z=11.8
 env=null
 
 }
 if(root)root.traverse(a=>{if(a.geometry)a.geometry.dispose();if(a.material){if(a.material.map&&a.material.map!==texEarth)a.material.map.dispose();a.material.dispose()}})
 scene=new T.Scene();scene.environment=env;scene.environmentIntensity=.58
 root=new T.Group();scene.add(root);spinFns=[]
 for(let [x,y,z,c,k] of [[-4,6,7,0xfff2d7,2.5],[4,1,-2,0x5aabff,4],[-5,-4,2,0x5579e2,1.8]]){
 let l=new T.DirectionalLight(c,k);l.position.set(x,y,z);scene.add(l)}
}
function print(p,str,w,h,x,y,z,color=W,bg='#06142c',size=120){
 let tex=mapTex(768,256,(a)=>{a.fillStyle=bg;a.fillRect(0,0,768,256);a.fillStyle=color;a.font='bold '+size+'px sans-serif';a.textAlign='center';a.textBaseline='middle';a.fillText(str,384,129,706)})
 mesh(p,new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:tex}),x,y,z)
}
function bankCard(p,old,upi=false){
 let tex=mapTex(1536,964,(a,w,h)=>{
 let g=a.createLinearGradient(0,0,w,h);g.addColorStop(0,'#05277a');g.addColorStop(.53,'#245bd7');g.addColorStop(1,'#020b2f');a.fillStyle=old?'#eee1b9':g;a.fillRect(0,0,w,h)
 if(old){a.fillStyle='#0947a5';a.fillRect(0,0,w,248);a.fillStyle='#e7ac24';a.fillRect(0,771,w,214);a.fillStyle=W;a.font='bold 150px Georgia';a.fillText('BANKAMERICARD',56,170,1410);a.fillStyle='#142335';a.font='italic 90px Georgia';a.fillText('Bank of America',80,493)}
 else{
 for(let i=0;i<49;i++){a.strokeStyle='rgba(135,208,255,.34)';a.lineWidth=2;a.beginPath();a.ellipse(980+i*13,-200,850+i*11,550+i*15,-.43,0,6.28);a.stroke()}
 a.font='52px monospace';a.fillStyle=W;a.fillText(upi?'CREDIT   /   INDIA':'P L A T I N U M',99,151)
 a.font='italic 900 175px sans-serif';a.fillText(upi?'RuPay':'VISA',967,848,486)
 for(let i=0;i<4;i++){a.lineWidth=10;a.strokeStyle=W;a.beginPath();a.arc(374,386,43+i*23,-.77,.77);a.stroke()}
 }
 a.font='78px monospace';a.fillStyle=old?'#2e3037':'#d1dcff';a.fillText('••••   ••••   1958',86,659)})
 cube(p,5.2,3.27,.083,material(ice,.83),0,0,0,.039)
 let shape=new T.Shape();shape.moveTo(.04,0);shape.lineTo(.96,0);shape.quadraticCurveTo(1,0,1,.062);shape.lineTo(1,.94);shape.quadraticCurveTo(1,1,.96,1);shape.lineTo(.04,1);shape.quadraticCurveTo(0,1,0,.94);shape.lineTo(0,.06);shape.quadraticCurveTo(0,0,.04,0)
 let m=mesh(p,new T.ShapeGeometry(shape),material(0xffffff,.26,.28,tex),-2.60,-1.635,.043);m.scale.set(5.2,3.27,1)
 if(!old)chip(p,-1.78,.32,.061,.36)
}
function chip(p,x,y,z,k){
 let obj=new T.Group();p.add(obj);obj.position.set(x,y,z);obj.scale.setScalar(k)
 cube(obj,2.11,1.7,.13,material(brass,.84,.2),0,0,0,.065)
 for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++)cube(obj,.64,.49,.044,material(i?0xe0af57:0xffd886,.78,.21),.683*i,.523*j,.078,.021)
}
function device(p){
 cube(p,2.95,4.91,.69,material(0x121c2a,.46),0,0,0,.27)
 cube(p,2.62,2.13,.075,material(0x050b16),0,1,.35,.03)
 print(p,N==3?'APPROVED':N==121?'BANK  TRANSFER':'$5.00',2.35,.92,0,1.13,.4,N==3?'#79ffd2':W,'#071b35',140)
 for(let j=0;j<4;j++)for(let i=0;i<3;i++){
 let x=(i-1)*.795,y=-.44-j*.515
 cube(p,.696,.425,.155,material(j==3?[0xb23b2e,brass,0x23ac86][i]:0x394658,.2),x,y,.397,.075)
 if(j<3)print(p,String(j*3+i+1),.37,.22,x,y,.479,W,'#354257',213)
 }
 for(let j=0;j<3;j++)cube(p,.26,.02,.06,flat(0x51f3c3),-.42+j*.42,1.876,.396)
 let cr=new T.Group();p.add(cr);bankCard(cr,false);cr.scale.setScalar(.39);cr.rotation.z=-.24
 spinFns.push(()=>{cr.position.set(1.94-.58*Math.sin(P*u),2.55-.61*Math.sin(P*u),1.2-.48*Math.sin(P*u))})
}
function city(p,one){
 let body=material(0xc9d5e4,.47),roof=material(cobalt),glass=material(0x21406a,.68),accent=material(brass,.64)
 cube(p,5.15,.17,3.92,glass,0,-1.39,0,.08)
 if(one){
 for(let j=0;j<3;j++)cube(p,4.6-.28*j,.15,3.1-.27*j,body,0,-1.22+j*.15,0)
 cube(p,3.58,2.09,1.18,glass,0,.16,-.47)
 for(let k=0;k<6;k++){
 let x=(k-2.5)*.64
 mesh(p,new T.CylinderGeometry(.17,.195,2.05,16),body,x,.16,.83)
 cube(p,.47,.16,.48,accent,x,1.18,.83)
 }
 cube(p,4.14,.21,2.64,body,0,1.35,0)
 let triangle=mesh(p,new T.CylinderGeometry(.01,2.88,.95,4),roof,0,1.92,0);triangle.rotation.y=.785;triangle.scale.z=.64
 print(p,'BANK',2.36,.585,0,1.78,1.35,Y,'#102450',156)
 }else{
 for(let j=-2;j<=2;j++)for(let k=-1;k<=1;k++){
 let h=.65+2.42*(.5+.5*Math.sin(j*1.6+4*k));cube(p,.68,h,.83,(j+k)%2?roof:body,j*.93,-1.29+h/2,k*1.28,.04)
 for(let l=0;l<4;l++)cube(p,.59,.059,.04,l==2?accent:glass,j*.93,-1.22+h*(l+1)*.18,k*1.28+.42)
 }
 for(let j=-1;j<=1;j++){let ob=mesh(p,new T.SphereGeometry(.105,12,10),flat(brass),0,-1.1,j*.87+.56);spinFns.push(()=>ob.position.x=4.8*((t*.31+.25*j+1)%1)-2.4)}
 }
}
function build(){
 initScene();prev=N
 if(K=='Tterminal')device(root)
 if(K=='Tcard'||K=='Told')bankCard(root,K=='Told',N==125)
 if(K=='Tcards'||K=='Tstack'){
 for(let j=0;j<5;j++){let p=new T.Group();root.add(p);bankCard(p,true);p.scale.setScalar(.66);p.position.z=j*.1;p.position.y=-.8+j*.32;spinFns.push(()=>{p.rotation.z=(j-2)*(.05+.16*e);p.position.x=(j-2)*(.1+.39*e)})}
 }
 if(K=='Tphone'){
 cube(root,2.72,5.32,.32,material(ice,.91),0,0,0,.14);cube(root,2.61,5.2,.13,material(0x040813),0,0,.154,.06)
 print(root,'Wallet',1.89,.64,0,1.67,.238);print(root,'••••   1958',2.12,.56,0,-1.65,.238,A)
 let p=new T.Group();root.add(p);bankCard(p,false);p.scale.setScalar(.453);spinFns.push(()=>p.position.z=.33+.7*sinus())
 }
 if(K=='Tserver'){
 for(let j=0;j<8;j++){let y=(j-3.5)*.51
 cube(root,3.5,.46,2.45,material(0x20314a,.65),0,y,0,.066)
 for(let k=0;k<11;k++)cube(root,.12,.24,.06,material(0x030716),k*.19-1.5,y,1.24)
 for(let l=0;l<4;l++){let lamp=cube(root,.1,.06,.04,flat(l==0?0xffbd33:0x40efda),.76+l*.19,y,1.255);spinFns.push(()=>lamp.visible=Math.sin(t*8+j+l)>.03)}
 }}
 if(K=='Tbank'||K=='Tcity')city(root,K=='Tbank')
 if(K=='Tchip'){
 chip(root,0,0,0,1.66)
 for(let i=-4;i<=4;i++)for(let dir of [-1,1]){
 cube(root,1.05,.04,.04,material(brass,.4),dir*2.29,i*.3,0)
 let b=mesh(root,new T.SphereGeometry(.08,10,8),flat(0x8de4ff),0,i*.3,0);spinFns.push(()=>b.position.x=dir*(1.78+(t*.92+i*.29+3)%1))
 }}
 if(K=='Tcoin'){
 let disc=mesh(root,new T.CylinderGeometry(2.07,2.07,.31,88),material(0xe8ad3e,.84,.21),0,0,0);disc.rotation.x=P/2
 for(let r of [1.72,1.97])mesh(root,new T.TorusGeometry(r,.044,10,90),material(0xffdf94,.7),0,0,.162)
 let coin=mapTex(512,512,a=>{a.fillStyle='#603d0c';a.font='bold 277px Georgia';a.textAlign='center';a.fillText(N==73?'20¢':'$',256,341,389)})
 mesh(root,new T.PlaneGeometry(3.2,3.2),new T.MeshBasicMaterial({map:coin,transparent:true}),0,0,.178)
 }
}
function sinus(){return Math.sin(P*u)}
function objectScene(){
 if(prev!==N)build()
 let y=K=='Tcoin'?-.96+1.92*u:K=='Tterminal'?-.41+.85*u:-.76+1.31*u
 root.rotation.set(['Tserver','Tbank','Tcity'].includes(K)?.39:.18+.11*sinus(),y,.09*Math.sin(u*4+N))
 root.position.y=.1*Math.sin(t*.89)
 root.scale.setScalar((K=='Tterminal'?.87:.96)*(.86+.13*e+.025*u))
 spinFns.forEach(f=>f());engine.render(scene,cam)
 C.drawImage(engine.domElement,928,130,936,936)
 if(N==139)title('01   Shared/Infrastructure','Own the shared layer')
 else if(N==129)title(t<4?'Digital wallets':t<13?'A digital token':'The network stays','A wallet can still use Visa')
 else title()
}
function drawEarth(){
 if(prev!==N){initScene();prev=N
 const mat=new T.MeshPhongMaterial({map:texEarth,shininess:7,specular:0x121e32})
 mesh(root,new T.SphereGeometry(2.81,72,56),mat,0,0,0)
 const air=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:'varying vec3 n; varying vec3 v;void main(){vec4 p=modelViewMatrix*vec4(position,1.);v=normalize(-p.xyz);n=normalize(normalMatrix*normal);gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec3 n;varying vec3 v;void main(){float q=pow(1.-max(dot(v,n),0.),3.);gl_FragColor=vec4(.15,.47,1.,q);}'})
 mesh(root,new T.SphereGeometry(2.836,72,56),air,0,0,0)
 function xyz(lat,lon){let a=lon*P/180,b=lat*P/180;return new T.Vector3(Math.cos(a)*Math.cos(b),Math.sin(b),-Math.sin(a)*Math.cos(b)).multiplyScalar(2.83)}
 let coords=[[51,0],[40,-74],[19,73],[25,55],[1,104],[-24,28],[35,140],[6,3]]
 for(let [j,k] of [[0,1],[0,3],[3,2],[3,5],[2,4],[4,6],[7,0]]){
 let a=xyz(...coords[j]),b=xyz(...coords[k]);let curve=new T.QuadraticBezierCurve3(a,a.clone().add(b).normalize().multiplyScalar(3.55+a.distanceTo(b)*.23),b)
 mesh(root,new T.TubeGeometry(curve,40,.011,5,false),flat(0xffca54),0,0,0)
 let dot=mesh(root,new T.SphereGeometry(.052,10,8),flat(0xffffee),0,0,0);spinFns.push(()=>dot.position.copy(curve.getPoint((u*2+k*.16)%1)))
 }}
 root.rotation.set(.31,-P/2-(N==17?1.6:N==64?.13:N==153?-.25:.85)+1.09*u,0)
 spinFns.forEach(f=>f());engine.render(scene,cam)
 C.drawImage(engine.domElement,953,146,920,920)
}
async function loadMap(s){texEarth=await new T.TextureLoader().loadAsync(s);texEarth.colorSpace=T.SRGBColorSpace}
